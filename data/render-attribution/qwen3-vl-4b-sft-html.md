# render-attribution/Qwen3-VL-4B-SFT-HTML

## Resumen

Qwen3-VL-4B-SFT-HTML es un ajuste fino supervisado (SFT) del modelo multimodal Qwen3-VL-4B-Instruct de Alibaba, especializado en una unica tarea: generar un documento HTML completo con CSS en linea que reproduzca visualmente una captura de pantalla de una pagina web. Lo desarrolla el grupo render-attribution en el contexto del articulo "Who Drew That Pixel? Fine-Grained Visual Attribution for Image-to-Code Generation and Editing" (arXiv:2612.00307), y sirve como modelo de partida para los entrenamientos posteriores con GRPO y RA-GRPO descritos en dicho trabajo.

El modelo parte de una arquitectura transformer multimodal (vision-lenguaje) de aproximadamente 4.440 millones de parametros, con un repositorio de 8,9 GB en precision original safetensors. El ajuste se realizo sobre 44.000 paginas del dataset WebSight, lo que le permite convertir imagenes de interfaces web en codigo HTML funcional, una tarea relevante para prototipado rapido, reconstruccion de interfaces y pipelines de evaluacion de modelos image-to-code.

Es relevante ahora porque la generacion de codigo a partir de imagenes (image-to-code) esta cobrando peso como tarea de evaluacion multimodal, y este modelo publica resultados medibles en Design2Code con una mejora sustancial sobre su base. Su licencia Apache 2.0 y su tamano contenido (4B) lo hacen accesible para experimentacion en hardware de consumo, aunque su alcance esta deliberadamente limitado a la tarea HTML.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal vision-lenguaje (familia Qwen3-VL), tipo qwen3_vl |
| Parametros totales | 4.437.815.808 (4,44B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible en la model card (los pesos se distribuyen en safetensors; al ser un modelo transformers estandar es cuantizable a 8 y 4 bits, pero no se documenta) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo es un ajuste fino del Qwen3-VL-4B-Instruct, un transformer multimodal que procesa pares imagen-texto. La model card no detalla la arquitectura interna del backbone (numero de capas, dimension del encoder visual, mecanismo de atencion), por lo que esos datos deben consultarse en la model card del modelo base Qwen3-VL-4B-Instruct. Lo que si se especifica es el proceso de ajuste: SFT sobre 44.000 paginas del dataset WebSight, con el objetivo de mapear capturas de pantalla de paginas web a documentos HTML con CSS en linea.

El prompt de entrenamiento e inferencia es fijo: "Generate the complete HTML document (with inline CSS) that reproduces this webpage screenshot. The page is 1280 pixels wide.", con la captura situada antes del texto y asumiendo un ancho de pagina de 1280 pixeles. La receta de entrenamiento y la lista de datos estan publicadas en el repositorio de codigo (`train/sft_html/` y `data/html_sft.tsv`). No se documenta en la informacion disponible si hubo RLHF, DPO u otras fases de alineacion adicionales; el modelo es explicitamente el punto de partida SFT sobre el que se entrenan despues GRPO y RA-GRPO (este ultimo publicado como adaptador separado en render-attribution/RA-GRPO-HTML-4B).

## Capacidades

- Generacion de HTML completo con CSS en linea a partir de una captura de pantalla de pagina web.
- Reproduccion de layout, texto, posicion y color de los elementos visuales de la pagina (se evalua precisamente en esas cuatro dimensiones).
- Procesamiento de imagen y texto conjuntamente (pipeline image-text-to-text).
- Conversacional segun los tags del repositorio, heredado del modelo base Instruct.
- Capacidades del modelo base Qwen3-VL-4B-Instruct (razonamiento, codigo, vision general) potencialmente presentes pero no garantizadas tras el ajuste especializado; la model card no las documenta para este checkpoint.
- No se documenta soporte de tool calling, function calling ni modos de razonamiento extendido (etiquetas think) en este ajuste.
- Capacidades multilingues: no disponibles.

## Casos de uso

- Prototipado de interfaces a partir de mockups: dado un diseno en imagen, el modelo genera HTML con CSS en linea listo para revisar y refinar, acelerando la conversion de diseno a codigo en equipos de frontend.
- Reconstruccion de paginas existentes: a partir de una captura de una web en produccion se puede obtener una aproximacion del HTML para migraciones, auditorias o documentacion de componentes.
- Generacion de datos sinteticos para entrenamiento: el HTML generado puede servir como corpus para entrenar o evaluar otros modelos image-to-code o para aumentar datasets de pares imagen-codigo.
- Evaluacion de modelos multimodales: al estar entrenado especificamente para Design2Code, es un baseline util para comparar la calidad de otros modelos en la tarea de screenshot-to-HTML con las mismas metricas (Block, Text, Position, Color).
- Automatizacion de pruebas visuales: generar HTML de referencia a partir de capturas para comparar contra el render real en pipelines de regresion visual.
- Investigacion en atribucion visual: al ser el modelo SFT base del paper de render-attribution, sirve para reproducir experimentos de GRPO y RA-GRPO y estudiar que partes de la imagen influyen en cada fragmento de codigo generado.
- Clonado rapido de componentes: recortar una seccion de una web (tarjeta, formulario, navbar) y obtener su HTML para reutilizarlo en otro proyecto.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre Design2Code (puntuaciones x100):

| Metrica | Qwen3-VL-4B-SFT-HTML | Qwen3-VL-4B-Instruct (base) |
|---|---|---|
| Block | 67,0 | 42,4 |
| Text | 73,2 | 45,6 |
| Position | 61,9 | 38,6 |
| Color | 64,0 | 39,6 |

El ajuste SFT mejora todas las metricas entre 24 y 28 puntos sobre el modelo base. No se han publicado en la informacion disponible resultados de MMLU, HumanEval, GSM8K ni otros benchmarks generales para este checkpoint.

## Requisitos de hardware

- VRAM estimada en precision original (safetensors, ~8,9 GB de pesos): en torno a 10-12 GB para inferencia, mas el overhead del encoder visual y del contexto; se recomienda al menos 16 GB para trabajar con comodidad.
- Cuantizado a 8 bits: aproximadamente 5-6 GB de pesos; cuantizado a 4 bits: aproximadamente 3-4 GB, aunque la model card no documenta cuantizaciones oficiales.
- GPU recomendadas: A100 o H100 para lotes grandes y evaluacion a escala; RTX 4090 (24 GB) para inferencia comoda en precision original; RTX 3090 o 4080 (16-24 GB) tambien suficientes.
- Cabe en GPU de consumo: si, en tarjetas con 16 GB o mas en precision original, y en tarjetas de 8-12 GB con cuantizacion.
- Opciones de despliegue: transformers (libreria declarada), y al ser un modelo transformers estandar es compatible con vLLM, TGI y llama.cpp/Ollama previa conversion a GGUF; no se documentan integraciones oficiales con estos frameworks.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3-VL-4B-SFT-HTML | 4,44B | no disponible | Screenshot a HTML (especializado) | Apache 2.0 | Hugging Face |
| Qwen3-VL-4B-Instruct | ~4B | no disponible | Multimodal general | Apache 2.0 | Hugging Face |
| RA-GRPO-HTML-4B (adaptador del mismo grupo) | 4,44B (base + adaptador) | no disponible | Screenshot a HTML (GRPO) | no disponible | Hugging Face |

La comparativa con modelos image-to-code de otros autores (por ejemplo, variantes especializadas de la familia Qwen2.5-VL o modelos propietarios evaluados en Design2Code) no esta disponible en la informacion proporcionada; para una comparacion rigurosa conviene consultar la tabla del paper arXiv:2612.00307.

## Limitaciones y advertencias

- Modelo altamente especializado: fuera de la tarea screenshot-to-HTML su rendimiento puede degradarse respecto al Qwen3-VL-4B-Instruct original, ya que el SFT sobre 44k paginas puede haber estrechado sus capacidades generales.
- Dependencia del prompt: el entrenamiento usa un prompt fijo con ancho de pagina de 1280 pixeles; capturas con otras dimensiones o prompts distintos pueden producir resultados peores.
- Riesgo de alucinacion: puede inventar texto, elementos o estilos que no aparecen en la captura, especialmente en paginas densas o con tipografias poco comunes.
- Sesgo de dominio: entrenado sobre WebSight, por lo que puede fallar en interfaces no web (apps moviles, dashboards nativos) o en disenos muy alejados de la distribucion del dataset.
- Idiomas soportados no documentados; el comportamiento multilingue del HTML generado no esta garantizado.
- Longitud de contexto no documentada, lo que dificulta planificar el procesamiento de capturas muy grandes o de alta resolucion.
- Licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantias ni soporte; conviene validar la calidad del HTML generado antes de usarlo en produccion.
- Solo 17 descargas y 0 likes en el momento de la consulta: ecosistema muy pequeno, sin validacion comunitaria independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/render-attribution/Qwen3-VL-4B-SFT-HTML
- Modelo base: https://huggingface.co/Qwen/Qwen3-VL-4B-Instruct
- Adaptador RA-GRPO: https://huggingface.co/render-attribution/RA-GRPO-HTML-4B
- Paper: https://arxiv.org/abs/2612.00307
- Codigo: https://github.com/render-attribution/render-attribution
- Pagina del proyecto: https://render-attribution.github.io
