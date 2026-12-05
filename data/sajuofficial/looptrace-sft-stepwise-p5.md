# sajuofficial/looptrace-sft-stepwise-p5

## Resumen

looptrace-sft-stepwise-p5 es un adaptador LoRA (PEFT) publicado por el usuario sajuofficial sobre el modelo base thinkingmachines/TML-d24-varloop-research. El adaptador se ha entrenado mediante ajuste supervisado (SFT) con un enfoque "stepwise" para la tarea de trazado de codigo sin cadena de pensamiento (no-CoT code tracing), es decir, predecir la traza de ejecucion de un programa sin generar razonamiento intermedio explicito. Fue desarrollado para la competicion White Circle Halo, en la pista ft-inkling ("Depth on demand").

El modelo base pertenece a la familia de investigacion TML (Thinking Machines Lab) y su nombre sugiere una arquitectura con bucles variables ("varloop") y una dimension interna de 24, aunque no se dispone de documentacion publica que confirme las especificaciones exactas. El adaptador tiene un tamano de repositorio de 0,2 GB, coherente con pesos LoRA de baja dimension sobre un transformer de tamano pequeno o mediano.

La relevancia de esta ficha es limitada: se trata de un artefacto de investigacion con cero descargas y cero likes en el momento de la consulta, sin licencia declarada ni pipeline definido. Resulta util como referencia para quienes estudien tecnicas de SFT stepwise aplicadas al razonamiento sobre codigo sin CoT, pero no como componente listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre transformer; arquitectura del modelo base no disponible |
| Parametros totales | No disponible (adaptador de 0,2 GB; parametros del base no disponibles) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (el repo contiene safetensors PEFT; no se publican versiones GGUF ni cuantizadas) |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El artefacto es un adaptador PEFT que debe cargarse junto al modelo base thinkingmachines/TML-d24-varloop-research. El nombre del base sugiere un diseno con bucles recurrentes de profundidad variable ("varloop"), una linea de investigacion orientada a aumentar el computo efectivo por token mediante iteraciones internas en lugar de escalar parametros. No se dispone de detalles publicos sobre el numero de capas, dimension oculta, atencion o contexto nativo del modelo base.

El entrenamiento del adaptador es SFT (supervised fine-tuning) con estrategia stepwise, orientado a la tarea de code tracing sin CoT: dado un fragmento de codigo y un punto de ejecucion, el modelo debe producir el estado del programa paso a paso sin emitir razonamiento explicito. No se documentan en la model card el numero de tokens de entrenamiento, la composicion del dataset, ni si hubo etapas de RLHF o DPO. Tampoco se detallan innovaciones adicionales como decodificacion especulativa o atencion lineal.

## Capacidades

- Trazado de codigo sin cadena de pensamiento (no-CoT code tracing): genera la traza de ejecucion de un programa de forma directa, sin pasos de razonamiento intermedios.
- Razonamiento stepwise sobre estado de programa, entrenado especificamente para producir estados intermedios de ejecucion.
- Ajuste fino mediante LoRA sobre el modelo base, lo que permite combinar el adaptador con el base original.
- Soporte de tool calling: no disponible.
- Soporte de agentes y razonamiento multi-paso general: no disponible.
- Capacidades multilingues: no disponibles.
- Capacidades especiales (vision, audio, thinking mode): no disponibles.

## Casos de uso

- Evaluacion de tecnicas no-CoT en investigacion: el adaptador sirve como referencia reproducible para comparar trazado de codigo con y sin cadena de pensamiento sobre el mismo modelo base.
- Analisis de ejecucion de programas en entornos educativos: dado un fragmento de codigo y un punto de parada, el modelo puede producir el estado de las variables paso a paso, util para generar explicaciones automaticas en plataformas de ensenanza de programacion.
- Depuracion asistida sin razonamiento visible: integrado en un IDE, el adaptador puede predecir la traza de un fragmento sospechoso para localizar donde diverge el comportamiento esperado, sin exponer al usuario cadenas de pensamiento largas.
- Generacion de datasets de trazas: usar el adaptador para sintetizar pares (codigo, traza) que alimenten otros entrenamientos o pruebas de sistemas de analisis estatico.
- Benchmarking de modelos de razonamiento sobre codigo: la pista ft-inkling de la competicion White Circle Halo proporciona un marco de evaluacion comparativa para medir "depth on demand".
- Reproduccion de experimentos de PEFT: el adaptador, de solo 0,2 GB, es ligero de cargar y sirve para estudiar el efecto de SFT stepwise sobre un base de investigacion sin necesidad de infraestructura grande.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible con precision; el adaptador ocupa 0,2 GB y requiere cargar ademas el modelo base completo, cuyas dimensiones no se documentan.
- GPU recomendadas: no disponible; depende del modelo base. Si el base es de menos de 7B, una RTX 4090 (24 GB) seria suficiente en fp16; si es mayor, se requeririan A100 o H100.
- Cabe en consumer GPU: probablemente si, dado el tamano reducido del adaptador, pero condicionado al tamano del base (no confirmado).
- Opciones de despliegue: carga mediante la libreria peft de Hugging Face junto al base; vLLM, llama.cpp, Ollama o TGI no estan confirmados para este adaptador ni para el base.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No disponible. No se conocen adaptadores publicos comparables sobre el mismo modelo base ni alternativas directas de no-CoT code tracing con especificaciones verificables.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados; al ser un adaptador de investigacion sin evaluacion publica, no se puede descartar sesgo heredado del modelo base.
- Riesgo de alucinacion: alto en tareas fuera del dominio de code tracing, ya que el ajuste SFT se ha especializado en una unica tarea y no se han publicado evaluaciones de robustez.
- Limitaciones de contexto o idioma: no disponibles; no se declaran idiomas soportados ni longitud de contexto.
- Restricciones de licencia para uso comercial: la licencia no esta declarada, por lo que no se puede asumir uso comercial permitido; ademas, la licencia del modelo base debe verificarse por separado.
- Caveats para produccion: cero descargas y cero likes en el momento de la consulta, sin pipeline definido ni documentacion de evaluacion; no es un artefacto validado para produccion.
- Dependencia del modelo base: el adaptador no funciona de forma autonoma y requiere thinkingmachines/TML-d24-varloop-research, cuya disponibilidad y terminos no se detallan.

## Enlaces

- Hugging Face del modelo: https://huggingface.co/sajuofficial/looptrace-sft-stepwise-p5
- Writeup de la competicion: https://huggingface.co/spaces/sajuofficial/looptrace-writeup
- Modelo base: https://huggingface.co/thinkingmachines/TML-d24-varloop-research
