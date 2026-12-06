# sienglyheng/qwen25-nl2vis-v2

## Resumen

`sienglyheng/qwen25-nl2vis-v2` es un adaptador LoRA (PEFT) publicado en Hugging Face que se aplica sobre el modelo base `Qwen/Qwen2.5-1.5B-Instruct`. El identificador del repositorio sugiere una especialización en generación de visualizaciones a partir de lenguaje natural (NL2Vis, natural language to visualization), aunque la model card no documenta explícitamente esta finalidad ni ningún otro detalle del entrenamiento. El autor del repositorio es el usuario `sienglyheng`.

El modelo base, Qwen2.5-1.5B-Instruct, es un transformer decoder-only de 1.540 millones de parámetros desarrollado por el equipo Qwen de Alibaba, con una ventana de contexto de 32.768 tokens y capacidades de instrucción, tool calling y multilingüismo (incluido español). El adaptador publicado ocupa aproximadamente 0,1 GB, lo que es coherente con un conjunto de pesos LoRA sobre un modelo de ese tamaño.

La relevancia de esta ficha es limitada: se trata de un artefacto de investigación con cero descargas y cero likes en el momento de la consulta, una model card sin rellenar (plantilla por defecto) y sin licencia, idiomas ni benchmarks declarados. Resulta útil como referencia de un fine-tuning PEFT concreto, pero no como modelo listo para producción sin una evaluación previa por parte del usuario.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer decoder-only Qwen2.5-1.5B-Instruct |
| Parametros totales | 1.540 millones (modelo base); rango y alpha del adaptador no disponibles |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 32.768 tokens (heredada del modelo base Qwen2.5-1.5B-Instruct) |
| Tipos de cuantizacion | no disponible (el adaptador se distribuye en safetensors; el base admite cuantizaciones estándar como GPTQ, AWQ y GGUF, pero no se documentan aquí) |
| Idiomas soportados | no disponibles en la model card; el base Qwen2.5 soporta más de 29 idiomas, incluido el español |
| Licencia | no disponible |
| Formato de pesos | safetensors (adaptador PEFT) |

## Arquitectura y entrenamiento

El artefacto es un adaptador LoRA entrenado con la librería PEFT (versión 0.14.0 según la model card) sobre Qwen2.5-1.5B-Instruct. No se especifican el rango, el alpha, los módulos objetivo ni la estrategia de fusión. El modelo base es un transformer decoder-only con atención de tipo causal, normalización RMSNorm, activación SwiGLU y embeddings RoPE, entrenado por Alibaba con un corpus multilingüe de varios billones de tokens y posteriormente alineado mediante instrucción y preferencias.

La model card no aporta información sobre el dataset de entrenamiento del adaptador, el número de pasos, la composición de los datos, la existencia de RLHF/DPO o cualquier innovación técnica. El nombre del repositorio (`nl2vis`) sugiere un corpus de pares lenguaje natural → especificación de visualización (por ejemplo, Vega-Lite, Plotly o similar), pero esto es una inferencia a partir del identificador y no un dato confirmado. No se documentan hiperparámetros de entrenamiento ni régimen de precisión.

## Capacidades

- Generación de texto instructivo y conversacional, heredada del modelo base Qwen2.5-1.5B-Instruct.
- Razonamiento básico, matemáticas elementales y generación de código, siempre limitado por el tamaño de 1,5B parámetros.
- Tool calling y function calling: el base Qwen2.5-Instruct los soporta de forma nativa; no se confirma que el adaptador los preserve.
- Capacidad multilingüe del base (más de 29 idiomas, incluido español); el adaptador podría haberla degradado o reforzado, sin datos.
- Posible especialización en conversión de lenguaje natural a especificaciones de visualización (NL2Vis), inferida del nombre del repositorio y no documentada.
- No dispone de visión, audio ni modo de razonamiento extendido (thinking mode).

## Casos de uso

- Prototipado de asistentes de generación de gráficos: usar el adaptador para transformar una consulta en lenguaje natural en una especificación de visualización (por ejemplo, JSON de Vega-Lite) y renderizarla en un frontend; adecuado por el probable dominio de entrenamiento, aunque requiere validación manual.
- Experimentación académica con PEFT: servir como ejemplo reproducible de fine-tuning LoRA sobre Qwen2.5-1.5B-Instruct para comparar con otras recetas.
- Generación de borradores de código de visualización en Python (matplotlib, Plotly) en entornos de cuaderno, con revisión humana obligatoria.
- Chatbot interno de bajo coste: al caber en una GPU de consumo, puede desplegarse para tareas conversacionales sencillas donde no se requiera alta precisión.
- Extracción de intenciones en pipelines de BI: convertir preguntas de negocio en plantillas de consulta o descripciones de gráficos que luego se validan con un motor determinista.
- Base para un segundo fine-tuning: el adaptador puede servir como punto de partida (o descartarse) en proyectos que necesiten NL2Vis sobre un dominio concreto, como finanzas o salud.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia del modelo base en FP16: en torno a 3 GB de pesos más overhead de activaciones y KV cache; con cuantización de 4 bits (GPTQ/AWQ/GGUF) baja a aproximadamente 1-1,5 GB.
- GPU recomendadas: cualquier GPU con al menos 6-8 GB de VRAM para FP16 (RTX 3060, RTX 4060, RTX 4090); A100/H100 no son necesarias para este tamaño.
- Cabe en GPU de consumo: sí, en RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4090 y similares; también en Apple Silicon con llama.cpp.
- Opciones de despliegue: al ser un adaptador PEFT, requiere cargar el base con Transformers + PEFT, o fusionar el adaptador y exportar a GGUF para llama.cpp/Ollama; vLLM y TGI admiten adaptadores LoRA en algunos casos, pero la compatibilidad con este artefacto concreto no está verificada.
- Latencia y throughput: no disponibles; para un 1,5B en una RTX 4090 se esperan decenas de tokens por segundo, pero no hay mediciones publicadas para este adaptador.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| sienglyheng/qwen25-nl2vis-v2 | 1,5B (base) + LoRA | 32.768 (base) | no disponible | Hugging Face, 0 descargas |
| Qwen/Qwen2.5-1.5B-Instruct | 1,5B | 32.768 | Apache 2.0 (según el modelo base) | Hugging Face, ampliamente usado |
| Qwen/Qwen2.5-Coder-1.5B-Instruct | 1,5B | 32.768 | Apache 2.0 | Hugging Face, orientado a código |
| meta-llama/Llama-3.2-1B-Instruct | 1,2B | 128.000 | Llama 3.2 Community License | Hugging Face, requiere aceptación |

No hay datos de rendimiento del adaptador que permitan comparaciones cuantitativas; la comparación se limita a parámetros, contexto y licencia.

## Limitaciones y advertencias

- Model card sin rellenar: no hay información sobre sesgos, datos de entrenamiento, evaluación ni uso previsto.
- Licencia no declarada: no se puede garantizar el uso comercial; hay que contactar con el autor o asumir la licencia del modelo base (Apache 2.0) solo para el base, no para el adaptador.
- Riesgo de alucinación heredado del base de 1,5B, especialmente en tareas de razonamiento complejo o generación de especificaciones de visualización inválidas.
- El adaptador puede haber degradado capacidades generales del base (olvido catastrófico) al especializarse en NL2Vis; no hay evaluación que lo confirme.
- Sin datos de idiomas: el soporte del español depende del base y no está verificado tras el fine-tuning.
- Cero descargas y cero likes: no hay evidencia de uso en producción ni de validación por la comunidad.
- El identificador del repositorio sugiere NL2Vis, pero la funcionalidad real no está documentada; cualquier uso en producción exige una evaluación propia.
- No se especifican restricciones de contexto del adaptador; se asume el contexto del base, pero no está verificado.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/sienglyheng/qwen25-nl2vis-v2
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
- Paper de referencia citado en la model card (Lacoste et al., 2019): https://arxiv.org/abs/1910.09700
- Librería PEFT: https://github.com/huggingface/peft
- Calculadora de impacto medioambiental: https://mlco2.github.io/impact
