# Saadktk/qwen2.5-0.5b-urdu-cpt-sft

## Resumen

qwen2.5-0.5b-urdu-cpt-sft es un modelo de lenguaje compacto derivado de Qwen/Qwen2.5-0.5B, adaptado al urdu mediante un proceso en dos fases: preentrenamiento continuo (continual pre-training) con LoRA sobre una mezcla del 75 % de urdu y el 25 % de ingles de replay, seguido de ajuste fino supervisado (SFT) bilingue tambien con LoRA. Lo desarrolla el usuario de Hugging Face Saadktk como proyecto de semestre titulado "Building a Bilingual (Urdu-English) Compact Language Model via Continual Pre-Training and Instruction Tuning".

El modelo aborda un problema concreto: los modelos compactos de 0,5B parametros entrenados mayoritariamente en ingles tienen un rendimiento muy pobre en urdu. La ficha reporta una evaluacion con LLM-as-a-Judge (escala 1-5) donde la variante cpt_sft obtiene 2,90 global y 2,59 en prompts en urdu, frente a 2,45 global y 1,32 en urdu del modelo base. Es relevante para quienes necesitan un asistente bilingue urdu-ingles desplegable en hardware muy limitado, aunque el propio autor advierte de que no es apto para usos de alto riesgo.

La arquitectura es la de Qwen2 (transformer decoder-only), con tokenizador y formato de chat ChatML. La informacion disponible no detalla la longitud de contexto ni los parametros activos (no es un modelo MoE).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Qwen2) con adaptadores LoRA |
| Parametros totales | 0,5B (modelo base Qwen2.5-0.5B; recuento exacto no disponible) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos en safetensors; cuantizaciones GGUF no publicadas) |
| Idiomas soportados | Urdu (ur) e ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (tamano del repo: 1,0 GB) |

## Arquitectura y entrenamiento

Se parte de Qwen/Qwen2.5-0.5B, un transformer decoder-only de 0,5B parametros. El entrenamiento consta de dos etapas con LoRA: (1) preentrenamiento continuo con una mezcla del 75 % urdu y 25 % ingles de replay para evitar el olvido catastrofico, usando como corpus Urdu Wikipedia, CC-100 Urdu y noticias en urdu auto-rastreadas, mas FineWeb-Edu en ingles como replay; (2) ajuste fino supervisado sobre un conjunto bilingue urdu-ingles construido con urdu-instruct, Alpaca en urdu e ingles, Aya (urdu), Dolly y XL-Sum (ur/en). El formato de chat es ChatML con los tokens especiales de inicio y fin de turno de Qwen.

No se indica en la informacion disponible el numero total de tokens de entrenamiento, la configuracion de LoRA (rango, alfa) ni si hubo etapas de RLHF o DPO. El autor presenta el modelo como la version final del proyecto, con dos variantes intermedias (instruct y sft_direct) evaluadas junto a la final.

## Capacidades

- Generacion de texto bilingue urdu-ingles, con instruccion de responder en el mismo idioma del usuario.
- Seguimiento de instrucciones conversacionales multi-turno mediante plantilla ChatML.
- Resumen y comprension basica de texto derivada del uso de XL-Sum y Dolly en el SFT.
- Responder preguntas factuales sencillas en urdu y en ingles (con fiabilidad limitada, ver limitaciones).
- Conversacion de asistente generalista con rol de sistema configurable.
- No se documenta soporte de tool calling, function calling, agentes, vision, audio ni modo de razonamiento explicito.

## Casos de uso

- Asistente conversacional en urdu para atencion al ciudadano: el modelo acepta un mensaje de sistema que fija el idioma de respuesta y gestiona dialogos simples; adecuado por su licencia Apache 2.0 y por poder ejecutarse en CPU o GPU de gama baja.
- Generacion de respuestas en ingles con soporte puntual de urdu en aplicaciones educativas: sirve para ejercicios de traduccion y practica de idioma en entornos con recursos minimos, aunque la calidad en urdu es inferior a la de ingles (3,20 frente a 2,59 en la evaluacion del autor).
- Resumenes breves de noticias en urdu: el corpus de entrenamiento incluye noticias en urdu y XL-Sum, por lo que el modelo puede producir resumenes cortos de articulos, siempre con revision humana.
- Prototipado rapido de chatbots bilingues: al ser un modelo de 0,5B en safetensors, se carga con la libreria transformers estandar y permite iterar en local sin infraestructura.
- Filtrado o clasificacion ligera de texto en urdu/ingles: puede usarse como generador de etiquetas o categorias simples en pipelines de preprocesado, dado su bajo coste de inferencia.
- Base para investigacion sobre adaptacion linguistica de modelos compactos: el autor documenta el pipeline CPT+SFT con LoRA y las variantes intermedias, lo que lo convierte en una referencia reproducible para experimentos academicos.
- Componente de generacion en aplicaciones embebidas o de borde: el tamano de 0,5B permite ejecucion en dispositivos con poca memoria, con la advertencia de no usarlo en tareas criticas.

## Benchmarks y rendimiento

Evaluacion con LLM-as-a-Judge en escala 1-5 reportada por el autor:

| Modelo | Global | Prompts en urdu | Prompts en ingles |
|---|---|---|---|
| base | 2,45 | 1,32 | 3,57 |
| instruct | 2,55 | 1,75 | 3,35 |
| sft_direct | 2,88 | 2,56 | 3,20 |
| cpt_sft (este modelo) | 2,90 | 2,59 | 3,20 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K ni similares) en la informacion disponible. El evaluador, el prompt y el conjunto de evaluacion del LLM-as-a-Judge no se detallan en la model card.

## Requisitos de hardware

- VRAM estimada para inferencia en precision completa (fp16/bf16): aproximadamente 1-1,5 GB para pesos y activaciones de una secuencia corta; el repo ocupa 1,0 GB.
- En cuantizacion de 8 bits o 4 bits (si se generan cuantizaciones propias, ya que no se publican GGUF): entorno a 0,5-1 GB.
- GPUs recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4060, RTX 4090) con amplio margen; tambien cabe en GPU integrada y en CPU con llama.cpp si se convierte a GGUF.
- Despliegue: transformers (metodo documentado por el autor), vLLM o TGI para servir en produccion, llama.cpp u Ollama solo tras convertir los pesos a GGUF.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.
- Cabe en GPU consumer de gama baja y en placas como Jetson o Raspberry Pi con cuantizacion, aunque no hay datos medidos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| qwen2.5-0.5b-urdu-cpt-sft | 0,5B | No disponible | 2,90 global / 2,59 urdu (LLM-as-a-Judge del autor) | Apache 2.0 | Hugging Face |
| Qwen2.5-0.5B (base) | 0,5B | No disponible en esta ficha | 2,45 global / 1,32 urdu (misma evaluacion) | Apache 2.0 | Hugging Face |
| Qwen2.5-0.5B-Instruct | No disponible en esta ficha | No disponible en esta ficha | 2,55 global / 1,75 urdu (misma evaluacion) | Apache 2.0 | Hugging Face |
| Otros modelos compactos multilingues | No disponible | No disponible | No disponible | No disponible | No disponible |

La comparativa se limita a las variantes del mismo proyecto y al modelo base, porque no se han encontrado otros modelos comparables en la informacion proporcionada. Los resultados de las tres variantes Qwen provienen de la misma evaluacion del autor, con el mismo juez y el mismo conjunto de prompts, por lo que son comparables entre si pero no con cifras publicadas en otros contextos.

## Limitaciones y advertencias

- Con 0,5B parametros el modelo comete errores factuales con frecuencia; el propio autor advierte de alucinaciones.
- Se observan cambios de idioma (code-switching) ocasionales y repeticiones, especialmente en generaciones largas en urdu.
- El rendimiento en ingles (3,20) es inferior al del modelo base (3,57), lo que indica cierto olvido catastrofico tras el ajuste al urdu.
- No apto para usos de alto riesgo (sanidad, legal, financiero) segun la model card.
- La longitud de contexto efectiva no esta documentada; no se recomienda asumir la ventana nominal de Qwen2.5 sin verificarla.
- La evaluacion es autocontenida (LLM-as-a-Judge, 1-5) y no se acompana de benchmarks estandar ni de conjuntos de evaluacion publicos.
- Licencia Apache 2.0: permite uso comercial, pero el modelo base Qwen2.5-0.5B impone sus propios terminos y se debe mantener la atribucion correspondiente.
- No hay cuantizaciones publicadas ni soporte documentado de tool calling o agentes; cualquier uso de este tipo requiere validacion previa.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta, sin evidencia externa de uso o verificacion por terceros.

## Enlaces

- Hugging Face: https://huggingface.co/Saadktk/qwen2.5-0.5b-urdu-cpt-sft
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B
