# piyushgupta53/inkling-daw-cua

## Resumen

Inkling DAW CUA es un adaptador LoRA (rango 32) de tipo Computer-Use Agent (CUA) entrenado sobre el modelo base `thinkingmachines/Inkling-2-Mini` mediante refuerzo por politicas on-policy (GRPO). La tarea objetivo es operar estaciones de audio digital (DAW) exclusivamente a partir de pixeles: recibe capturas de pantalla de 1280×800 de un entorno Linux headless y emite acciones de raton y teclado, sin arboles de accesibilidad, sin atajos de terminal y sin coordenadas en el prompt.

El adaptador se entreno unicamente sobre LMMS 1.2.2 y se evaluo en cuatro suites, incluyendo transferencia zero-shot a REAPER 7.86. El repositorio ocupa 1.5 GB y se publica bajo licencia Apache 2.0 con la libreria PEFT. Es relevante porque documenta con trazas completas un caso de RL aplicado a agentes visuales de interfaz grafica, mostrando donde mejora (tareas faciles en canciones no vistas: 71.4% a 95.2%) y donde degrada (flujos nuevos en LMMS: 36.1% a 22.2%).

Se trata de un experimento de investigacion con 0 descargas y 0 likes en el momento de la consulta; no es un modelo de produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador PEFT LoRA (rango 32) sobre transformer multimodal (LMM) `thinkingmachines/Inkling-2-Mini` |
| Parametros totales | No disponible (repo de 1.5 GB; el adaptador entrena attn, mlp y unembed) |
| Parametros activos | No disponible (no es MoE segun la informacion disponible) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (PEFT), libreria `peft` |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA de rango 32 con `train_attn=True`, `train_mlp=True` y `train_unembed=True` aplicado sobre `thinkingmachines/Inkling-2-Mini`. La entrada es una captura de pantalla de 1280×800 de Linux headless (LMMS 1.2.2) y la salida son acciones de raton y teclado; no se usan arboles de accesibilidad, atajos de terminal ni coordenadas explicitas en el prompt.

El entrenamiento emplea GRPO on-policy con normalizacion por episodio y turno (Dr. GRPO), PPO Clip-Higher con limites 0.8/1.28, tasa de aprendizaje 2e-5, lote de 4 tareas × 4 rollouts y 20 actualizaciones del optimizador. Las tareas de entrenamiento se filtraron por rollouts: 90 tareas de LMMS. La recompensa es binaria 0/1 de exito de tarea, sin recompensas densas por hitos. El autor reporta que el pico de rendimiento se alcanza en el paso 20 y que en el paso 35 hay sobreajuste (40.6% en canciones no vistas frente a 44.8% en el pico).

## Capacidades

- Control de interfaz grafica exclusivamente visual (pixel-only) sobre LMMS 1.2.2 en 1280×800.
- Emision de acciones de raton y teclado para manipular controles de un DAW (pistas, volumen, paneo, cadenas de efectos).
- Generalizacion a canciones no vistas de LMMS: 44.8% en el pico (paso 20) frente a 41.7% del base.
- Robustez ante renombrado aleatorio de pistas: 50.0% frente a 41.7% del base.
- Transferencia zero-shot a REAPER 7.86 sin haber visto esa aplicacion durante el entrenamiento: 36.7% en el paso 20 y 40.0% en el paso 35.
- Adquisicion de operaciones de cadena de efectos que el base no resolvia: FX Bypass de 0/3 a 3/3 y FX Order de 0/3 a 2/3 en REAPER.
- Sin soporte documentado de tool calling, function calling, agentes genericos ni capacidades multilingues.

## Casos de uso

- Automatizacion de tareas repetitivas en LMMS: el agente puede ejecutar ajustes de pistas y controles a partir de capturas de pantalla, util en entornos headless donde no hay arbol de accesibilidad disponible.
- Investigacion en RL para agentes visuales: las trazas completas publicadas en `piyushgupta53/daw-cua-traces` permiten replicar el entrenamiento GRPO con recompensa binaria y analizar el sobreajuste entre los pasos 20 y 35.
- Estudio de transferencia entre aplicaciones: el adaptador sirve como caso controlado para medir cuanto transfiere un CUA entrenado en un DAW a otro (LMMS a REAPER) sin datos de la aplicacion destino.
- Generacion de datos sinteticos de interaccion: los rollouts exitosos pueden usarse como demostraciones para entrenar modelos de control de interfaz en aplicaciones de audio.
- Prototipado de asistentes de accesibilidad en audio: un agente pixel-only es aplicable a interfaces sin etiquetas semanticas, aunque con las limitaciones de fiabilidad descritas.
- Evaluacion comparativa de metodos de RL: sirve como referencia de como la recompensa binaria 0/1 bloquea el aprendizaje en tareas multietapa que arrancan en 0/4 (`serial_bus`, `parallel_send`, `full_workflow`).

## Benchmarks y rendimiento

| Suite de evaluacion | Tareas | Base (paso 0) | Inkling DAW CUA (paso 20, pico) | GRPO paso 35 |
|---|---:|---:|---:|---:|
| Nivel 1, canciones LMMS no vistas | 96 | 41.7% (40/96) | 44.8% (43/96); faciles 71.4% a 95.2% | 40.6% (39/96) |
| Nivel 1, pistas renombradas | 12 | 41.7% (5/12) | 50.0% (6/12) | 50.0% (6/12) |
| Nivel 2, flujos nuevos en LMMS | 36 | 36.1% (13/36) | 22.2% (8/36) | 22.2% (8/36) |
| Nivel 3, zero-shot REAPER 7.86 | 30 | 33.3% (10/30) | 36.7% (11/30); FX Order 0/3 a 2/3 | 40.0% (12/30); FX Bypass 0/3 a 3/3 |

Datos adicionales reportados por el autor: 0 errores tecnicos en todas las ejecuciones; en REAPER, tareas de dificultad media pasan de 41.7% a 58.3% (N=30, descriptivo); regresion en `Mix + Pan` en REAPER de 2/3 a 0/3; las tareas multietapa `serial_bus`, `parallel_send` y `full_workflow` permanecen en 0/4.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El repo ocupa 1.5 GB en safetensors, pero el modelo base no esta cuantificado ni detallado en la informacion.
- GPU recomendadas: no disponible. El entrenamiento se hizo con lote de 4 tareas × 4 rollouts sobre capturas de 1280×800 en Linux headless, pero no se especifica hardware.
- Cabe en GPU consumer: no disponible.
- Opciones de despliegue: no disponibles de forma explicita; el adaptador se carga con la libreria `peft` sobre `thinkingmachines/Inkling-2-Mini`. No se documenta compatibilidad con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Inkling DAW CUA (adaptador) | No disponible | No disponible | 44.8% en canciones LMMS no vistas (44.8% vs 41.7% base) | Apache 2.0 | Hugging Face, 0 descargas |
| `thinkingmachines/Inkling-2-Mini` (base) | No disponible | No disponible | 41.7% LMMS no vistas; 36.1% flujos nuevos LMMS | No disponible | Hugging Face |
| Otros CUA pixel-only | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos de otros modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Regresion en flujos nuevos dentro de LMMS: la tasa estricta baja de 36.1% a 22.2%, atribuida a clics colaterales en controles vecinos (por ejemplo `master_vol` junto a `master_pitch`).
- Sin senal de aprendizaje en tareas multietapa que arrancan en 0/4 con recompensa binaria: `serial_bus`, `parallel_send` y `full_workflow` no progresan.
- Sobreajuste: el rendimiento maximo se da en el paso 20 y cae en el paso 35.
- Regresion concreta en REAPER: `Mix + Pan` pasa de 2/3 a 0/3.
- Evaluacion con muestras pequenas en varias suites (12, 30 y 36 tareas), por lo que los porcentajes tienen alta varianza; los propios resultados de REAPER se describen como "descriptivos".
- Dominio muy acotado: solo LMMS 1.2.2 a 1280×800; no hay evidencia de generalizacion a otras resoluciones, sistemas operativos o aplicaciones.
- Cero descargas y cero likes en la model card; no hay evidencia de uso en produccion ni validacion independiente.
- Licencia Apache 2.0 permite uso comercial del adaptador, pero no se aclaran los terminos del modelo base `thinkingmachines/Inkling-2-Mini`, que hay que verificar antes de cualquier despliegue.
- Riesgo de alucinacion de estado de interfaz: el agente decide en funcion de pixeles sin representacion estructural de los controles.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/piyushgupta53/inkling-daw-cua
- Trazas y benchmarks: https://huggingface.co/datasets/piyushgupta53/daw-cua-traces
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Imagen de resumen de evaluacion: `generalization_dashboard.png`
