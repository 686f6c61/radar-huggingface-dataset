# ThakiCloud/Thaki-Paxis-Lite-27B-GSPO-v0.2

## Resumen

Thaki-Paxis-Lite-27B-GSPO-v0.2 es un adaptador LoRA de rango 32 desarrollado por ThakiCloud sobre el modelo base Qwen/Qwen3.8-27B, orientado especificamente a agentes de tool calling que reparan bugs en repositorios de codigo. El adaptador se construye como continuacion del checkpoint Thaki-Paxis-Lite-27B-RFT-v0.1, aplicando 16 iteraciones de aprendizaje por refuerzo GSPO (Group Sequence Policy Optimization) sobre entornos de ejecucion reales en sandbox aislados.

El modelo no es un modelo completo, sino un adaptador PEFT que modifica los pesos de atencion y proyecciones del transformer base (496 modulos, all-linear). Su proposito es acotado: dado un bug inyectado en una libreria Python, el agente debe diagnosticarlo y corregirlo usando exclusivamente cuatro herramientas (`bash`, `read_file`, `write_file`, `claim`), y el exito se decide por tests ocultos. Esto lo hace relevante para pipelines de reparacion automatica de codigo y evaluacion de agentes, no como modelo generalista.

El checkpoint se publica con una honestidad metodologica notable: los resultados son solo de conjunto de desarrollo (40 tareas), la mejora de +4.6 pp frente al modelo de partida tiene un intervalo de confianza al 95% que incluye el cero, y no se realizo evaluacion sellada. El modelo base Qwen3.8-27B aporta una ventana de contexto y capacidades que no se detallan en la model card del adaptador.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer hibrido Qwen3.8-27B; rango 32, all-linear, 496 modulos |
| Parametros totales | No disponible (adaptador de 1.9 GB de repo; el modelo base Qwen3.8-27B no detalla parametros en la informacion) |
| Parametros activos | No aplica (no es MoE segun la informacion disponible) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No evaluados; solo se ha probado BF16 base + LoRA (NVFP4 y otras cuantizaciones no evaluadas) |
| Idiomas soportados | No disponible (la model card esta en ingles y coreano; no se declaran idiomas) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (`adapter_model.safetensors` y `peft-causal-lm/` con claves renombradas) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen3.8-27B, descrito en la model card como arquitectura hibrida, con LoRA de rango 32 sobre todas las capas lineales (496 modulos). El punto de partida es Thaki-Paxis-Lite-27B-RFT-v0.1, un adaptador entrenado previamente con RFT cuyas trayectorias docentes provienen de harness-hub/Qwen3.8-27B-super-adapter. Sobre esa base se aplican 16 iteraciones de GSPO, cada una con 4 tareas y 8 rollouts, tasa de aprendizaje 2e-5 y clip range [0.8, 1.28].

La senal de recompensa es el exito en tests ocultos, con una penalizacion de 0.25 por falsa finalizacion (declarar exito sin haberlo logrado). Las tareas proceden de mutaciones sobre librerias Python con licencia permisiva (MIT, BSD, Apache-2.0), ponderadas hacia aquellas donde la politica inicial falla a veces. Se empleo una region de confianza frente a los pesos iniciales con un cambio efectivo de peso limitado a 1.5; el entrenamiento se detuvo en la iteracion 16 porque se alcanzo ese limite durante tres iteraciones consecutivas, sin colapso conductual observado. El exito medio en tareas de entrenamiento subio del 58% (primeras 8 iteraciones) al 73% (ultimas 8).

## Capacidades

- Reparacion de bugs en librerias Python mediante un bucle agente de hasta 20 turnos de herramientas.
- Tool calling restringido a cuatro herramientas: `bash`, `read_file`, `write_file` y `claim` (esta ultima para declarar finalizacion).
- Razonamiento multi-paso dentro de un sandbox aislado, con inspeccion de ficheros, ejecucion de comandos y escritura de parches.
- Modo thinking desactivado en la configuracion evaluada (thinking off).
- No se declaran capacidades de vision, audio, matematicas generales ni generacion de texto abierta mas alla del bucle agente.
- Capacidades multilingues no documentadas.

## Casos de uso

- Reparacion automatica de bugs en CI/CD: el adaptador puede integrarse en un pipeline que, ante un test fallido, lance un agente con las cuatro herramientas para inspeccionar el repositorio, reproducir el fallo y escribir un parche, usando los tests ocultos como criterio de aceptacion.
- Evaluacion de agentes de codigo: sirve como politica de referencia para medir tasas de exito, falsas finalizaciones y numero de llamadas a herramientas en entornos controlados, dado que la model card documenta estas metricas.
- Generacion de parches sobre librerias open source: al haberse entrenado con mutaciones de proyectos MIT/BSD/Apache-2.0, encaja en flujos de mantenimiento de dependencias con licencias compatibles.
- Investigacion en RL para agentes: el checkpoint documenta el efecto de GSPO con region de confianza y sirve como punto de comparacion frente a RFT y Super GSPO en estudios de escalado de rango (32 frente a 96).
- Automatizacion de tareas de refactorizacion acotadas: con `read_file` y `write_file` puede aplicar cambios localizados en ficheros Python dentro de un sandbox, siempre que se validen con tests.
- Banco de pruebas de robustez: util para medir falsas finalizaciones (13.5% en desarrollo) y comportamiento bajo peticiones concurrentes en vLLM, donde el autor advierte de diferencias frente a ejecuciones secuenciales.

## Benchmarks y rendimiento

Resultados en conjunto de desarrollo (40 tareas, 156 episodios validos de 160; 4 episodios perdidos por fallos de arranque del sandbox). BF16 base + LoRA, thinking off, temperatura 0.8, hasta 20 turnos, 4 intentos por tarea, vLLM 0.29.0.

| Metrica | Lite RFT v0.1 (inicio) | Este modelo | HF Super (rango 96) | Super GSPO v0.1 (rango 96) |
|---|---|---|---|---|
| Exito | 75.0% (120/160) | 79.5% (124/156) | 76.9% (123/160) | 88.1% (141/160) |
| Falsa finalizacion | 21% | 13.5% | No disponible | 5.6% |
| Llamadas a herramientas por episodio | 8.9 | 9.1 | No disponible | 9.3 |
| Tokens totales por exito | 48k | 48.5k | No disponible | 46k |

Diferencias pareadas en exito con bootstrap por tarea, IC 95%: +4.6 pp [−1.3, +10.8] frente a Lite RFT v0.1 (10 tareas mejor, 5 peor, 25 igual); +2.7 pp [−3.3, +8.5] frente a HF Super; −8.5 pp [−16.3, −1.7] frente a Super GSPO. Los dos primeros intervalos incluyen el cero, por lo que no se establece mejora ni paridad. No se realizo evaluacion sellada.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; el adaptador pesa 1.9 GB y requiere cargar el modelo base Qwen3.8-27B en BF16, cuyo requisito de VRAM no se detalla en la informacion.
- GPU recomendadas: no especificadas por el autor; el despliegue documentado usa vLLM 0.29.0, lo que implica GPUs de datacenter (A100, H100 o similares) para el modelo base de 27B en BF16.
- Cabe en GPU consumer: no confirmado; un modelo de 27B en BF16 no cabe en GPUs de 24 GB sin cuantizacion, y las cuantizaciones no han sido evaluadas.
- Opciones de despliegue: vLLM con `Qwen3_5ForConditionalGeneration` (script `serve/serve_vllm.sh`); PEFT con `AutoModelForCausalLM` usando el layout `peft-causal-lm/`.
- Latencia y throughput: no disponibles; solo se documentan 48.5k tokens totales por exito y 9.1 llamadas a herramientas por episodio.
- Advertencia critica: con el layout de claves incorrecto, vLLM omite silenciosamente el adaptador y se ejecuta el modelo base.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Exito (desarrollo) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Thaki-Paxis-Lite-27B-GSPO-v0.2 | LoRA rango 32 sobre 27B | No disponible | 79.5% (124/156) | Apache-2.0 | Hugging Face |
| Thaki-Paxis-Lite-27B-RFT-v0.1 | LoRA rango 32 sobre 27B | No disponible | 75.0% (120/160) | Apache-2.0 | Hugging Face |
| HF Super | LoRA rango 96 sobre 27B | No disponible | 76.9% (123/160) | Apache-2.0 | Hugging Face |
| Super GSPO v0.1 | LoRA rango 96 sobre 27B | No disponible | 88.1% (141/160) | Apache-2.0 | Hugging Face |

## Limitaciones y advertencias

- Los numeros son solo de conjunto de desarrollo (156 episodios); la diferencia frente al modelo de partida no esta establecida estadisticamente (IC 95% incluye el cero).
- No se realizo evaluacion sellada ni pre-registro; el autor advierte que en un conjunto sellado el modelo Super GSPO bajo de 88.1% a 81.3%, por lo que cabe esperar numeros inferiores en tareas no vistas.
- Alcance limitado a reparacion de bugs en Python con thinking off y base BF16; NVFP4 y otras cuantizaciones no evaluadas.
- Riesgo de falsa finalizacion del 13.5% en desarrollo: el agente puede declarar exito sin haber reparado el bug.
- En vLLM con LoRA sobre esta arquitectura hibrida se han observado salidas bajo peticiones concurrentes distintas de las secuenciales.
- Los datos docentes del modelo de partida provienen de HF Super, entrenado con conjuntos publicos de tareas de agentes.
- El limite de region de confianza (1.5) es un ajuste experimental, no un limite validado; el entrenamiento se detuvo al alcanzarlo.
- Sesgos conocidos: no documentados.
- Licencia Apache-2.0 permite uso comercial, pero debe respetarse el NOTICE y la licencia del modelo base Qwen3.8-27B (tambien Apache-2.0).

## Enlaces

- Hugging Face: https://huggingface.co/ThakiCloud/Thaki-Paxis-Lite-27B-GSPO-v0.2
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Checkpoint de partida: https://huggingface.co/ThakiCloud/Thaki-Paxis-Lite-27B-RFT-v0.1
- Adaptador docente: https://huggingface.co/harness-hub/Qwen3.8-27B-super-adapter
