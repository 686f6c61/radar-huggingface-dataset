# reaperdoesntknow/MoA-155M

## Resumen

MoA-155M es un modelo de generacion de texto publicado por el usuario reaperdoesntknow bajo el paraguas de Convergent Intelligence LLC: Research Division. Se distribuye en Hugging Face con la etiqueta de pipeline text-generation, licencia Apache 2.0 y un unico idioma declarado: ingles. El nombre sugiere un modelo de tipo Mixture of Agents (MoA) con aproximadamente 155 millones de parametros, aunque la model card no confirma explicitamente ni la arquitectura ni el recuento exacto de parametros.

La model card es practicamente una plantilla autogenerada por Hugging Face: la mayoria de los campos (desarrollador, tipo de modelo, datos de entrenamiento, hiperparametros, evaluacion) figuran como "More Information Needed". La unica informacion tecnica concreta es la lista de datasets empleados (TIGER-Lab/MathInstruct y yahma/alpaca-cleaned), el tamano del repositorio (0,4 GB) y la pertenencia a un marco teorico propio denominado Discrepancy Calculus (DISC), descrito por el autor en un documento aparte.

Por su tamano y su enfoque declarado en matematicas e instrucciones, el modelo parece orientado a experimentacion e investigacion mas que a produccion. La ausencia de benchmarks, de detalles de arquitectura y de documentacion de entrenamiento limita seriamente cualquier evaluacion rigurosa: quien lo adopte debe asumir que esta trabajando con un artefacto de investigacion poco documentado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (el nombre sugiere Mixture of Agents; sin confirmar) |
| Parametros totales | aproximadamente 155M (segun el nombre del modelo; no confirmado en la model card) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (repositorio en formato transformers; no se listan GGUF ni otras variantes) |
| Idiomas soportados | ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | pesos de transformers (pytorch); no se especifica safetensors de forma explicita |

## Arquitectura y entrenamiento

No se dispone de informacion sobre la arquitectura interna. El identificador "MoA" apunta a un esquema de Mixture of Agents, pero la model card no describe capas, atencion, tokenizador ni objetivo de entrenamiento. Tampoco se indica el numero de tokens de entrenamiento, la composicion exacta del dataset ni si hubo fases de RLHF o DPO.

Los unicos datos de entrenamiento declarados son TIGER-Lab/MathInstruct (instrucciones matematicas) y yahma/alpaca-cleaned (instrucciones generales limpias), lo que sugiere un ajuste supervisado orientado a matematicas e instrucciones generales en ingles. El autor menciona un marco propio, Discrepancy Calculus (DISC), que trata las singularidades de entrenamiento (mesetas de perdida, colapso de modos, olvido catastrofico) como senales estructurales, e introduce conceptos como el operador de discrepancia, los conjuntos de salto y el "ghost imprinting". No hay evidencia publica e independiente de que estas tecnicas se hayan aplicado a este checkpoint concreto ni de sus efectos medibles.

## Capacidades

- Generacion de texto en ingles a partir de instrucciones.
- Razonamiento matematico basico y resolucion de problemas aritmeticos o algebraicos sencillos, a partir del ajuste sobre MathInstruct.
- Seguimiento de instrucciones generales, derivado del ajuste sobre alpaca-cleaned.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: limitadas al ingles declarado.
- Capacidades especiales (modo thinking, vision, audio): no disponibles.

## Casos de uso

- Experimentacion academica con modelos pequenos: util como punto de partida para estudiar el marco DISC y comparar el comportamiento de un modelo de 155M ajustado con instrucciones frente a lineas base.
- Prototipado rapido de asistentes de matematicas basicas: el ajuste sobre MathInstruct permite generar explicaciones paso a paso en tareas escolares sencillas, siempre con supervision humana.
- Generacion de datos sinteticos de bajo coste: por su tamano, puede ejecutarse en CPU o GPU de gama baja para producir borradores de pares instruccion-respuesta que luego se filtran.
- Educacion y demostraciones: sirve para ilustrar en clase como funciona un pipeline de transformers y un ajuste supervisado sobre datasets publicos.
- Pruebas de integracion con la libreria transformers: su reducido tamano (0,4 GB de repositorio) facilita validar pipelines de carga, tokenizacion e inferencia en entornos de CI.
- Investigacion sobre alineacion y sesgos en modelos pequenos: permite reproducir experimentos de evaluacion de sesgo y alucinacion a bajo coste computacional.
- Base para fine-tuning especifico de dominio: al ser Apache 2.0 y pequeno, puede ajustarse en una unica GPU para tareas concretas en ingles.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,3-0,6 GB en fp16 (155M parametros), y menos de 0,2 GB en cuantizacion de 4 bits si se generan pesos GGUF (no publicados).
- GPU recomendadas: cualquier GPU consumer moderna es suficiente; una RTX 3060, RTX 4060 o incluso una GTX 1650 cubren el modelo con holgura. Tambien funciona en CPU.
- Cabe en GPU consumer: si, en practicamente todas las GPU con al menos 1 GB de VRAM.
- Opciones de despliegue: transformers (via principal), y previsiblemente llama.cpp u Ollama si se convierten los pesos, aunque no se distribuyen variantes GGUF oficiales.
- Latencia y throughput estimados: no disponibles; por el tamano, se espera una latencia muy baja en GPU y aceptable en CPU, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| MoA-155M | ~155M (no confirmado) | no disponible | Apache 2.0 | Hugging Face | Documentacion minima; sin benchmarks |
| SmolLM2-135M (HuggingFaceTB) | 135M | 8K tokens (segun model card publica) | Apache 2.0 | Hugging Face | Modelo pequeno ampliamente documentado y evaluado |
| Qwen2.5-0.5B (Alibaba) | 0,5B | 32K tokens (segun model card publica) | Apache 2.0 | Hugging Face | Mayor tamano y contexto; multilingue |
| TinyLlama-1.1B | 1,1B | 2K tokens (segun model card publica) | Apache 2.0 | Hugging Face | Mayor capacidad, mas coste de inferencia |

La comparacion es orientativa: los datos de los modelos alternativos provienen de sus model cards publicas y no de una evaluacion conjunta con MoA-155M. Para MoA-155M no hay datos de rendimiento que permitan una comparacion cuantitativa.

## Limitaciones y advertencias

- Documentacion practicamente inexistente: la model card es una plantilla con la mayoria de campos sin rellenar, lo que impide verificar arquitectura, datos e hiperparametros.
- Ausencia total de benchmarks: no hay evidencia publicada de calidad, lo que desaconseja su uso en produccion sin evaluacion propia.
- Riesgo elevado de alucinacion: un modelo de 155M ajustado con instrucciones tiende a inventar hechos y a fallar en razonamiento complejo.
- Solo ingles: no se declara soporte de castellano ni de otros idiomas.
- Sesgos desconocidos: no se documenta ninguna evaluacion de sesgo; los datasets de origen (Alpaca, MathInstruct) arrastran los sesgos habituales de datos generados o filtrados automaticamente.
- Contexto desconocido: sin especificacion de ventana, no debe asumirse capacidad para conversaciones largas.
- Licencia Apache 2.0: permite uso comercial, pero el autor no ofrece garantias ni soporte; conviene revisar el documento DISC y las condiciones del portfolio Convergent Intelligence LLC.
- El marco teorico DISC no cuenta con validacion independiente publicada; tratarlo como propuesta de investigacion, no como garantia de calidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/reaperdoesntknow/MoA-155M
- Perfil del autor: https://huggingface.co/reaperdoesntknow
- Documento Discrepancy Calculus: Foundations and Core Theory: https://huggingface.co/reaperdoesntknow/Discrepancy_Calculus (DOI: 10.57967/hf/8194)
- Documento Structure Over Scale: https://huggingface.co/reaperdoesntknow/Structure-Over-Sc (enlace truncado en la model card)
- Dataset TIGER-Lab/MathInstruct: https://huggingface.co/datasets/TIGER-Lab/MathInstruct
- Dataset yahma/alpaca-cleaned: https://huggingface.co/datasets/yahma/alpaca-cleaned
- Paper de referencia sobre impacto ambiental citado en la model card (Lacoste et al., 2019): https://arxiv.org/abs/1910.09700
