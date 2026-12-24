# yeomtong/SRL-aware-SEPF

## Resumen

SRL-aware-SEPF es un paquete de plugins de inferencia de frase única desarrollado por el usuario yeomtong (con código de entrenamiento en el repositorio de GitHub philz0918/SRL-gated-fusion-SEPF). El sistema combina un predictor de etiquetado de roles semánticos (SRL) basado en BERT con cuatro cabeceras especializadas que detectan señales comunicativas en una frase: sentimiento, emoción, cortesía y formalidad (SEPF). Cada tarea se distribuye como un plugin autocontenido con su checkpoint, script y notebook de Jupyter.

El modelo resuelve un problema concreto: enriquecer clasificadores de texto con estructura semántica explícita (quién hace qué, sobre qué y con qué modificadores) en lugar de usar únicamente representaciones contextuales de BERT. La integración de la información SRL se realiza mediante atención por roles y fusión con compuertas (gated fusion), una variante direccional en el caso de las tareas externas (cortesía y formalidad). El repositorio ocupa 1,8 GB y depende del predictor SRL auxiliar yeomtong/srl_bert_model (~1 GB), que se descarga automáticamente en tiempo de ejecución.

El proyecto es relevante ahora por su enfoque modular y reproducible para análisis de señales comunicativas en inglés, con soporte opcional de explicaciones generadas por un LLM vía API compatible con OpenAI. La licencia Apache 2.0 facilita su uso en investigación y producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BERT con atención por roles SRL y gated fusion (fusión con compuertas); dirección ARG0 → ARG1 en tareas externas |
| Parametros totales | no disponible (repo de 1,8 GB con cuatro checkpoints; predictor SRL auxiliar de ~1 GB) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | checkpoints de PyTorch (pytorch) |

## Arquitectura y entrenamiento

Cada plugin parte de un modelo BERT al que se acopla un predictor SRL (yeomtong/srl_bert_model) que etiqueta el frame semántico de la frase. La información de roles se integra en la representación mediante atención por roles y fusión con compuertas, con distintas configuraciones según la tarea: emoción usa ARG1 + ARGM + PRED; sentimiento usa ARGM + PRED sin fusión (concatenación); cortesía y formalidad usan SRL direccional (ARG0 → ARG1). En los cuatro casos se omite la capa MLP final. La model card indica que se compararon seis configuraciones por tarea frente a líneas base de BERT vanilla; la fusión con compuertas resultó óptima para emoción, cortesía y formalidad, mientras que la concatenación sin fusión fue superior en sentimiento.

Los detalles de entrenamiento (número de tokens, composición del dataset, procesos de RLHF/DPO) no están disponibles en la información proporcionada. La model card sí indica que las etiquetas de emoción provienen de GoEmotions (28 etiquetas), las de sentimiento constan de 4 clases, la formalidad es binaria (1 = formal, 0 = informal) y la cortesía emplea una puntuación de 0 a 4. El código de entrenamiento está en GitHub. No se menciona decodificación especulativa ni atención lineal u otras innovaciones adicionales.

## Capacidades

- Detección de emoción: clasificación en 28 etiquetas de GoEmotions a partir de una frase.
- Análisis de sentimiento: 4 etiquetas además de una puntuación continua en el rango -1 a +1.
- Detección de formalidad: clasificación binaria y puntuación de 0 (informal) a 1 (formal).
- Detección de cortesía: puntuación de 0 a 4 (checkpoint actualmente afectado por un issue temporal).
- Salida interpretable: cada predicción incluye las descripciones del frame SRL que informaron al modelo.
- Explicaciones naturales opcionales: función que convierte la predicción en una rationale breve mediante una API compatible con OpenAI, desactivada por defecto.
- Soporte multilingüe: no; solo inglés.
- Tool calling, agentes y multi-step reasoning: no disponible; el modelo no está orientado a esas tareas.

## Casos de uso

- Moderación de comunidad: clasificar mensajes en inglés en las 4 categorías de sentimiento y las 28 emociones para priorizar revisiones humanas, aprovechando que cada predicción incluye el frame SRL que la justifica.
- Atención al cliente: evaluar la cortesía de las interacciones y detectar emociones negativas para escalar conversaciones, con explicaciones opcionales generadas por LLM para el equipo de soporte.
- Análisis de reseñas: combinar la puntuación continua de sentimiento (-1 a +1) con etiquetas de emoción para segmentar opiniones de producto más allá de la polaridad binaria.
- Detección de estilo en contenido generado: clasificar formalidad (escala 0-1) en correos, documentación o mensajes de foro para enrutar o reformatear según el canal.
- Investigación en lingüística computacional: estudiar cómo varía la predicción de emoción o formalidad al modificar roles semánticos (por ejemplo, cambiar el ARG1 de una frase) usando las descripciones SRL devueltas.
- Evaluación de asistentes conversacionales: medir formalidad y cortesía de las respuestas generadas por un LLM en un pipeline de QA, comparándolas con un umbral configurable.
- Filtrado previo en pipelines de anonimización o análisis de sesgo: detectar frases con alta carga emocional antes de aplicar reglas posteriores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la documentación; el repositorio ocupa 1,8 GB y el predictor SRL auxiliar pesa ~1 GB, por lo que el total en disco ronda los 3 GB en la primera ejecución.
- GPU recomendadas: no disponible; la model card indica que una GPU es opcional pero más rápida.
- Cabe en GPU de consumo: previsiblemente sí (modelos tipo BERT con checkpoints de ~1 GB), aunque no se detallan modelos concretos.
- Opciones de despliegue: ejecución mediante scripts Python y notebooks de Jupyter (Google Colab); dependencias torch, transformers, huggingface_hub, scikit-learn, scipy, pandas, numpy, tqdm, openai y spaCy con en_core_web_md. No se menciona soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Tarea | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SRL-aware-SEPF | Emoción, sentimiento, cortesía, formalidad (SRL-aware) | no disponible | no disponible | Apache 2.0 | Hugging Face (yeomtong/SRL-aware-SEPF) |
| yeomtong/srl_bert_model | Predicción SRL | no disponible | no disponible | no disponible | Hugging Face (dependencia auxiliar) |
| BERT vanilla (línea base) | Clasificación de texto general | no disponible | no disponible | Apache 2.0 (BERT) | Hugging Face |
| no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

La model card indica que SRL-aware-SEPF se comparó internamente frente a líneas base de BERT vanilla en seis configuraciones por tarea, pero no se publican cifras comparativas en la información disponible.

## Limitaciones y advertencias

- Issue temporal en cortesía: el checkpoint de cortesía subido actualmente no es el archivo correcto y será reemplazado; la model card advierte explícitamente de no fiarse de sus puntuaciones. Emoción, sentimiento y formalidad no se ven afectados.
- Solo inglés: no hay soporte para castellano ni otros idiomas.
- Dependencia de estructura de carpetas: cada plugin carga su checkpoint desde su carpeta e importa módulos compartidos de carpetas superiores; romper la estructura del repositorio provoca fallos.
- Requiere Git LFS para clonar: sin él, los checkpoints se descargan como ficheros puntero.
- Primera ejecución pesada: las notebooks descargan ~3 GB (código, checkpoints y predictor SRL), y los scripts descargan ~1 GB al primer uso.
- Explicaciones LLM: requieren clave de API y endpoint compatible con OpenAI; por defecto están desactivadas.
- Riesgo de alucinación: no se documenta específicamente; al tratarse de clasificación supervisada de amplitud limitada, el riesgo se concentra en etiquetas de baja confianza y en las explicaciones generadas por LLM.
- Contexto de entrada: no se especifica longitud máxima; al funcionar sobre frases únicas no está pensado para documentos largos.
- Licencia: Apache 2.0 permite uso comercial sin restricciones adicionales conocidas, pero se deben cumplir las obligaciones de atribución.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/yeomtong/SRL-aware-SEPF
- Predictor SRL auxiliar: https://huggingface.co/yeomtong/srl_bert_model
- Código de entrenamiento en GitHub: https://github.com/philz0918/SRL-gated-fusion-SEPF
- Notebook de estados internos (emoción y sentimiento): https://huggingface.co/yeomtong/SRL-aware-SEPF/resolve/main/test-internal-states.ipynb?download=true
- Notebook de señales externas (formalidad y cortesía): https://huggingface.co/yeomtong/SRL-aware-SEPF/resolve/main/test-external-cues.ipynb?download=true
