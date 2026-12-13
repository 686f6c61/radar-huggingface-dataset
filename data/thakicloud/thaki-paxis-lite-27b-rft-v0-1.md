# ThakiCloud/Thaki-Paxis-Lite-27B-RFT-v0.1

## Resumen

Thaki-Paxis-Lite-27B-RFT-v0.1 es un adaptador LoRA de rango 32 desarrollado por ThakiCloud sobre el modelo base Qwen/Qwen3.8-27B. Su proposito es especializar al modelo en tareas de agente con tool calling orientadas a la reparacion automatica de bugs en repositorios de codigo Python, operando a traves de herramientas de shell y sistema de ficheros (bash, read_file, write_file, claim) dentro de un sandbox aislado. El adaptador se entrena mediante supervised fine-tuning sobre trayectorias exitosas generadas por un adaptador profesor de mayor rango (Thaki-Paxis-Super-27B-GSPO-v0.1, rango 96), sin refuerzo por el momento.

El modelo resulta relevante porque demuestra que un adaptador ligero (aproximadamente la mitad del tamano del adaptador profesor) puede elevar la tasa de exito en reparacion de bugs del 37,0 % del modelo base al 72,7 %, reduciendo ademas el numero de llamadas a herramientas por episodio de 19,1 a 9,8 y los tokens totales por exito de 232k a 54k. Es, por tanto, un punto de partida util para pipelines de agentes de codigo con restricciones de coste, aunque queda por debajo del adaptador profesor (77,3 %).

La informacion disponible no detalla el numero exacto de parametros totales ni la longitud de contexto del modelo base Qwen3.8-27B, por lo que esos datos se marcan como no disponibles. El adaptador se distribuye bajo licencia Apache-2.0 y esta pensado para servirse con vLLM sobre el modelo base en BF16.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (rango 32, alpha 64, dropout 0,05) sobre transformer hibrido Qwen3.8-27B (incluye proyecciones Mamba) |
| Parametros totales | no disponible (adaptador de ~1,9 GB; el modelo base no se especifica en la informacion) |
| Parametros activos | no disponible (no es MoE segun la informacion) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | solo evaluado en BF16; NVFP4 y otras cuantizaciones no evaluadas |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (adapter_model.safetensors; variante peft-causal-lm/ con claves renombradas) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen3.8-27B, un modelo de arquitectura hibrida que combina capas de atencion con proyecciones tipo Mamba (la model card menciona explicitamente las "Mamba projections"). El LoRA se inserta en todas las capas lineales, un total de 496 modulos, con rango 32, alpha 64, dropout 0,05 y learning rate 1e-4. El entrenamiento consistio en supervised fine-tuning sobre 485 trayectorias exitosas (mas 30 para validacion) generadas por el adaptador profesor HF Super, a partir de tareas de mutacion sobre librerias Python con licencias permisivas (MIT, BSD, Apache-2.0). No se utilizaron datos propietarios ni de clientes. La perdida se calculo unicamente sobre los turnos del asistente y se selecciono el mejor checkpoint por NLL de validacion (epoca 1 de 3). No se aplico reinforcement learning en esta version.

Una innovacion tecnica destacable es el formato de claves del safetensors, que debe coincidir con el layout esperado por vLLM (`...model.language_model.layers...`) para que el adaptador se cargue correctamente; con un layout incorrecto vLLM omite el adaptador de forma silenciosa y se ejecuta el modelo base. Se incluye una carpeta `serve/` con script de lanzamiento de vLLM y un cliente de ejemplo. La evaluacion se realizo con thinking desactivado, temperatura 0,8 y hasta 20 turnos de herramientas.

## Capacidades

- Reparacion de bugs en codigo Python mediante herramientas de shell y sistema de ficheros (bash, read_file, write_file, claim).
- Tool calling y uso de agentes multi-paso dentro de un sandbox aislado.
- Razonamiento orientado a tareas de ingenieria de software con verificación por tests ocultos.
- Generacion de texto (pipeline text-generation).
- Capacidades multilingues: no disponible en la informacion.
- Modo thinking: no evaluado (la evaluacion se hizo con thinking desactivado).
- Vision, audio u otras modalidades: no disponible.

## Casos de uso

- Reparacion automatica de bugs en CI/CD: el adaptador puede integrarse en un pipeline que, ante un test fallido, lance un agente que inspeccione el repositorio, localice el fallo y proponga un parche, con una tasa de exito del 72,7 % en el conjunto de evaluacion sellado.
- Mantenimiento de librerias open source: util para procesar issues de bugs en proyectos Python con licencias permisivas, reduciendo el trabajo manual de triaje y parcheo.
- Agentes de codigo con coste controlado: al reducir los tokens por exito de 232k a 54k y las llamadas a herramientas de 19,1 a 9,8, es adecuado para entornos con presupuesto de inferencia ajustado.
- Automatizacion de tareas de refactorizacion acotadas: el modelo puede aplicar mutaciones y verificar resultados con tests, siempre que la tarea se limite a reparaciones de tipo bug-fix.
- Generacion de parches asistida en entornos de desarrollo internos: desplegado con vLLM sobre el modelo base en BF16, puede servir como backend de un asistente de codigo para equipos que trabajen en Python.
- Evaluacion comparativa de adaptadores: sirve como referencia ligera frente al adaptador profesor de rango 96 en estudios de escalado de LoRA para agentes.
- Prototipado de agentes con tool calling: el cliente de ejemplo incluido en `serve/` facilita la integracion en prototipos de agentes que necesiten invocar herramientas de ficheros y shell.

## Benchmarks y rendimiento

Evaluacion sellada: 100 tareas de 30 repositorios, BF16, thinking off, temperatura 0,8, hasta 20 turnos, 4 intentos por tarea, vLLM 0.29.0.

| Metrica | Qwen3.8-27B base | Thaki-Paxis-Lite-27B-RFT-v0.1 | HF Super (rango 96) |
|---|---|---|---|
| Exito | 37,0 % (148/400) | 72,7 % (290/399) | 77,3 % (309/400) |
| Finalizacion falsa | 39,0 % | 22,3 % | 17,3 % |
| Llamadas a herramientas por episodio | 19,1 | 9,8 | 9,8 |
| Tokens totales por exito | 232k | 54k | 54k |

Frente a HF Super, la diferencia pareada es de -4,6 pp, con IC del 95 % [-9,1, -0,5] por tarea y [-8,3, -1,1] por cluster de repositorio, lo que indica que este modelo es peor que HF Super en este conjunto. Un episodio se perdio por fallo de infraestructura y no se repitio.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el adaptador pesa ~1,9 GB y requiere cargar el modelo base Qwen3.8-27B en BF16, por lo que la VRAM dependera del tamano de dicho modelo base (no especificado en la informacion).
- GPU recomendadas: no disponible en la informacion; por el tamano del modelo base se requiere previsiblemente hardware de clase datacenter (A100, H100) para BF16, aunque no se confirma.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: vLLM 0.29.0 (layout evaluado, con `Qwen3_5ForConditionalGeneration`) y `AutoModelForCausalLM` + PEFT mediante la carpeta `peft-causal-lm/`.
- Latencia y throughput: no disponibles; solo se documentan tokens totales por exito (54k) y llamadas por episodio (9,8).
- Advertencia: con LoRA sobre esta arquitectura hibrida en vLLM se han observado salidas distintas bajo peticiones concurrentes frente a secuenciales.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Exito en evaluacion sellada | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Thaki-Paxis-Lite-27B-RFT-v0.1 | LoRA rango 32 sobre Qwen3.8-27B | no disponible | 72,7 % | Apache-2.0 | Hugging Face |
| Thaki-Paxis-Super-27B-GSPO-v0.1 | LoRA rango 96 sobre Qwen3.8-27B | no disponible | 77,3 % | Apache-2.0 | Hugging Face |
| Qwen3.8-27B (base) | no disponible | no disponible | 37,0 % | Apache-2.0 | Hugging Face |

No se dispone de datos de otros modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Evaluado unicamente en misiones de reparacion de bugs en Python; no se reclama nada sobre otros lenguajes, tareas de horizonte largo, calidad de chat ni seguridad.
- Evaluado solo con el modelo base en BF16; NVFP4 y otras cuantizaciones no han sido evaluadas.
- Evaluado solo con thinking desactivado.
- El profesor (HF Super) se entreno con conjuntos publicos de tareas de agente, por lo que algunos repositorios de evaluacion podrian haber sido vistos previamente.
- Con LoRA sobre esta arquitectura hibrida en vLLM se han observado diferencias entre salidas concurrentes y secuenciales.
- Riesgo de finalizacion falsa del 22,3 %, superior al 17,3 % del adaptador profesor.
- Si se usa un layout de claves incorrecto, vLLM omite el adaptador de forma silenciosa y se ejecuta el modelo base, lo que invalida los resultados.
- Sesgos conocidos: no disponible en la informacion.
- Licencia Apache-2.0, permisiva para uso comercial, con aviso NOTICE por derivacion de Qwen3.8-27B y del adaptador profesor.

## Enlaces

- Hugging Face del modelo: https://huggingface.co/ThakiCloud/Thaki-Paxis-Lite-27B-RFT-v0.1
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Adaptador profesor: https://huggingface.co/harness-hub/Qwen3.8-27B-super-adapter
- Adaptador hermano de rango 96: https://huggingface.co/ThakiCloud/Thaki-Paxis-Super-27B-GSPO-v0.1
