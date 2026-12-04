# reaperdoesntknow/Qemma-sft

## Resumen

Qemma-sft es un modelo experimental de generacion de texto desarrollado por el usuario independiente reaperdoesntknow (Convergent Intelligence LLC, Research Division). Se trata de un hibrido creado a nivel de pesos que fusiona el cuerpo y la MLP de Gemma-3 (1B) de Google con el mecanismo de atencion y la cabeza de Qwen3-0.6B de Alibaba, proyectados y alineados a la dimension oculta de Gemma. Sobre esa base fusionada se aplica un ajuste supervisado (SFT) orientado a razonamiento paso a paso.

El modelo resuelve un problema de investigacion: explorar si es posible combinar arquitecturas de dos familias distintas (Gemma y Qwen) sin adaptadores, compartiendo tokenizer y plantilla de chat de Gemma-3, y evaluar como se comporta esa mezcla tras un entrenamiento ligero. No es un modelo de proposito general pensado para produccion, sino una pieza de investigacion dentro del marco teorico "Discrepancy Calculus" del autor.

Con un backbone de 26 capas, hidden size de 1152 y MLP de 6912, el modelo es de escala muy reducida (entorno a 1B parametros en el cuerpo). Su relevancia actual es limitada y de nicho: sirve como referencia para quienes investigan tecnicas de weight merging entre arquitecturas, destilacion y ajuste fino de bajo coste, mas que como alternativa a modelos comerciales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido: backbone Gemma-3 (26 capas, hidden 1152, MLP 6912) con atencion estilo Qwen3 reagrupada a 4x256 cabezas |
| Parametros totales | no disponible (repo de 28,1 GB; cuerpo de escala ~1B) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en bfloat16 en el ejemplo de uso) |
| Idiomas soportados | ingles (en) |
| Licencia | osl-3.0 |
| Formato de pesos | safetensors (via transformers); no se mencionan GGUF ni otros formatos |

## Arquitectura y entrenamiento

La arquitectura es un transformer denso construido por fusion de pesos: se toma el cuerpo y la MLP de Gemma-3 (1B) y se le injerta la atencion de Qwen3-0.6B, reagrupada a la configuracion de 4x256 cabezas de Gemma y proyectada a la dimension oculta de Gemma (1152). El tokenizer y la plantilla de chat son los de Gemma-3. No se emplean adaptadores: la fusion es a nivel de pesos, lo que constituye la innovacion principal del trabajo.

El entrenamiento es un SFT escalonado y de bajo coste: aproximadamente 512 pasos de warm-start con datos estilo Alpaca, 256 pasos adicionales de preentrenamiento sobre O1-OPEN/OpenO1-SFT, 128 pasos de SFT con Jackrong/gpt-oss-120b-reasoning-STEM-5K y 256 pasos de SFT con OpenO1-SFT. El objetivo declarado es el seguimiento de instrucciones y el razonamiento paso a paso. No se documentan tecnicas de RLHF/DPO, decodificacion especulativa ni atencion lineal. El marco teorico del autor (Discrepancy Calculus) plantea conceptos como el operador de discrepancia, los conjuntos de salto y el "ghost imprinting", pero no se aportan metricas de validacion de dichas tecnicas en la informacion disponible.

## Capacidades

- Generacion de texto conversacional en ingles.
- Seguimiento de instrucciones tras el ajuste SFT.
- Razonamiento paso a paso (stepwise reasoning) como objetivo declarado del entrenamiento.
- Soporte de plantilla de chat conversacional (rol user/assistant) mediante `apply_chat_template`.
- Ayuda basica en codigo y analisis, segun la model card (uso previsto: "code/help, analysis").
- Punto de partida para SFT/RLHF adicional por parte de terceros.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso con herramientas.
- Capacidades multilingues: limitadas al ingles segun la etiqueta de idioma.
- No se documentan capacidades de vision, audio ni modo thinking explicito.

## Casos de uso

- Investigacion en fusion de arquitecturas: utilizar el modelo como caso de estudio reproducible para analizar como se comporta un backbone Gemma con atencion Qwen tras el injerto de pesos, comparando perplejidad y calidad de generacion frente a cada modelo base por separado.
- Experimentos de destilacion y SFT de bajo coste: servir de base para probar recetas de ajuste fino con pocos pasos y datasets pequenos, dado que el autor documenta un pipeline escalonado con TRL que puede replicarse.
- Generacion de texto de corta longitud en ingles: usar el modelo para tareas de resumen, reescritura o respuesta a preguntas simples en entornos de prototipado donde no se requiere alta fiabilidad.
- Docencia y divulgacion: ilustrar en clases o articulos como se construye un modelo hibrido a nivel de pesos y que implicaciones tiene compartir tokenizer y plantilla de chat entre familias distintas.
- Evaluacion de marcos teoricos: emplear el modelo como banco de pruebas para las ideas de Discrepancy Calculus (operador de discrepancia, conjuntos de salto), midiendo cambios de comportamiento en los puntos de entrenamiento documentados.
- Base para RLHF experimental: partir de este checkpoint para aplicar DPO o RLHF en proyectos de investigacion que estudien la alineacion en modelos de escala reducida.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; por la escala del cuerpo (~1B) y el tamano del repo (28,1 GB, que incluye posibles checkpoints intermedios), la inferencia en bfloat16 requeriria del orden de 2-4 GB, aunque esta cifra es una estimacion orientativa y no un dato del autor.
- GPU recomendadas: no disponibles. Por escala, cabria en GPUs consumer con suficiente VRAM, pero no hay confirmacion oficial.
- Cabe en GPU consumer: probablemente si en tarjetas con 8 GB o mas en bfloat16, aunque no esta verificado por el autor.
- Opciones de despliegue: transformers (documentado en la model card); text-generation-inference aparece en las etiquetas del repo. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI de forma explicita mas alla de la etiqueta.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Qemma-sft | ~1B (cuerpo Gemma-3 1B + atencion Qwen3-0.6B) | no disponible | osl-3.0 | Hugging Face | Hibrido experimental, solo ingles, sin benchmarks |
| google/gemma-3-1b-it | 1B | no disponible en esta ficha | Gemma license | Hugging Face | Modelo base oficial de Google, con soporte multilingue y ecosistema amplio |
| Qwen/Qwen3-0.6B | 0.6B | no disponible en esta ficha | Apache 2.0 (segun modelo base) | Hugging Face | Modelo base oficial de Alibaba, ligero y ampliamente desplegado |

La comparacion se limita a los modelos base declarados, ya que no se dispone de datos de rendimiento del modelo hibrido ni de alternativas con la misma receta de fusion.

## Limitaciones y advertencias

- Riesgo de alucinacion: el propio autor advierte que el modelo puede inventar informacion.
- No apto para decisiones criticas: la model card excluye explicitamente usos en seguridad, medicina, legal o finanzas.
- Idioma: solo se declara soporte de ingles; el rendimiento en castellano no esta documentado.
- Licencia osl-3.0: es una licencia de tipo copyleft que impone obligaciones de compartir bajo la misma licencia las obras derivadas; conviene revisar sus terminos antes de cualquier uso comercial.
- Procedencia experimental: la fusion de pesos entre arquitecturas distintas no esta validada con benchmarks publicos, por lo que la calidad real es incierta.
- Entrenamiento muy corto: el numero de pasos documentados (512 + 256 + 128 + 256) es reducido, lo que limita la robustez del ajuste.
- Contexto no documentado: se desconoce la ventana de contexto efectiva, lo que dificulta planificar su uso en tareas de contexto largo.
- Sin garantias de mantenimiento: el modelo pertenece a un portfolio de investigacion personal y no se documenta soporte a largo plazo.
- Repo de gran tamano: 28,1 GB para un modelo de escala ~1B sugiere la presencia de checkpoints intermedios o pesos redundantes; conviene verificar el contenido antes de descargar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/reaperdoesntknow/Qemma-sft
- Perfil del autor: https://huggingface.co/reaperdoesntknow
- Marco teorico Discrepancy Calculus: https://huggingface.co/reaperdoesntknow/Discrepancy_Calculus (DOI: 10.57967/hf/8194)
- Structure Over Scale: https://huggingface.co/reaperdoesntknow/Structure-Over-Scale (DOI: 10.57967/hf/8165)
- Three Teachers to Dual Cognition: https://huggingface.co/reaperdoesntknow/DualMind_Methodolgy (DOI: 10.57967/hf/8184)
- Modelo base Gemma-3-1B-it: https://huggingface.co/google/gemma-3-1b-it
- Modelo base Qwen3-0.6B: https://huggingface.co/Qwen/Qwen3-0.6B
- Dataset OpenO1-SFT: https://huggingface.co/datasets/O1-OPEN/OpenO1-SFT
- Dataset Alpaca-cleaned: https://huggingface.co/datasets/yahma/alpaca-cleaned
- Dataset STEM-5K: https://huggingface.co/datasets/Jackrong/gpt-oss-120b-reasoning-STEM-5K
- Repositorio TRL: https://github.com/huggingface/trl
