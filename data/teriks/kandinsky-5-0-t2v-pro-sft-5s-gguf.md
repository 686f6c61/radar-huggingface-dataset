# Teriks/Kandinsky-5.0-T2V-Pro-sft-5s-GGUF

## Resumen

Kandinsky-5.0-T2V-Pro-sft-5s-GGUF es una cuantización del modelo de generación de vídeo texto-a-vídeo Kandinsky 5.0 T2V Pro, publicado por el desarrollador independiente Teriks mediante su herramienta dgenerate 6.0.0. El modelo original procede de kandinskylab y está afinado (SFT) para generar clips de 5 segundos a partir de una descripción textual. Esta ficha describe la versión cuantizada, que conserva la arquitectura y el comportamiento del modelo base pero reduce el peso en disco y los requisitos de memoria.

El modelo base emplea un transformer 3D (`Kandinsky5Transformer3DModel`) dentro del pipeline `Kandinsky5T2VPipeline`, con 19.311.325.248 parámetros en el componente transformer. La cuantización se ofrece en cuatro variantes: GGUF Q4_K_S (10,1 GB), GGUF Q8_0 (19,1 GB), safetensors float8_e4m3fn para ComfyUI (18,0 GB) e int8 tensorwise para ComfyUI (18,0 GB).

Su relevancia actual radica en que permite ejecutar un modelo de vídeo de casi 20 000 millones de parámetros en entornos de consumo y en flujos ComfyUI, algo inviable con los pesos originales en precisión completa. La licencia MIT del modelo base se mantiene sobre estos pesos, lo que facilita su uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer 3D (`Kandinsky5Transformer3DModel`) dentro del pipeline `Kandinsky5T2VPipeline` |
| Parametros totales | 19.311.325.248 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF Q4_K_S, GGUF Q8_0, safetensors float8_e4m3fn (ComfyUI), safetensors int8_tensorwise (ComfyUI) |
| Idiomas soportados | no disponible |
| Licencia | MIT (la del modelo base se aplica a estos pesos) |
| Formato de pesos | GGUF y safetensors |

## Arquitectura y entrenamiento

El modelo base es un generador texto-a-vídeo construido sobre un transformer 3D, empaquetado en el pipeline `Kandinsky5T2VPipeline` de Diffusers. El componente principal es `Kandinsky5Transformer3DModel`, con 19 311 325 248 parámetros. La variante `sft` indica un ajuste supervisado (supervised fine-tuning) sobre el modelo Pro, orientado a la generación de clips de 5 segundos (`5s`). No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni el uso de RLHF o DPO.

Esta publicación no reentrena el modelo: aplica cuantización post-entrenamiento con dgenerate 6.0.0 sobre el subfolder `transformer`. Se generan pesos GGUF con nombres de tensor nativos y de llama.cpp, además de safetensors con nombres de tensor de ComfyUI (sufijo `-comfy`) en float8_e4m3fn e int8 tensorwise. No se documentan innovaciones de decodificación ni mecanismos de atención específicos más allá de lo que aporta el modelo base.

## Capacidades

- Generación de vídeo a partir de texto (text-to-video) con clips de 5 segundos.
- Integración con ComfyUI mediante los safetensors cuantizados con nombres de tensor compatibles.
- Inferencia con llama.cpp y herramientas compatibles con GGUF (Q4_K_S y Q8_0).
- Uso dentro del ecosistema Diffusers conservando la configuración del repositorio original.
- Cuantización seleccionable según el equilibrio memoria/calidad: Q4_K_S para menor huella, Q8_0 e int8 para mayor fidelidad.
- No se documentan capacidades de tool calling, agentes, visión, audio ni modo de razonamiento explícito.

## Casos de uso

- Generación de clips cortos para redes sociales: el modelo produce vídeos de 5 segundos a partir de prompts, adecuado para prototipado rápido de contenido promocional o storyboards animados.
- Iteración creativa en ComfyUI: los safetensors float8_e4m3fn e int8 tensorwise con nombres de tensor ComfyUI permiten cargar el modelo directamente en grafos de nodos y encadenarlo con otros modelos del ecosistema.
- Despliegue en estaciones con GPU de consumo: la variante Q4_K_S (10,1 GB) reduce la huella lo suficiente para ejecutarse en GPUs con 12-16 GB de VRAM, algo imposible con los pesos completos.
- Investigación sobre cuantización de modelos de vídeo: las cuatro variantes permiten comparar calidad visual y fidelidad entre Q4_K_S, Q8_0, float8 e int8 sobre el mismo modelo base.
- Prototipado de pipelines de vídeo generativo en servidores con llama.cpp: los GGUF con nombres de tensor llama.cpp facilitan la integración en infraestructuras ya basadas en ese runtime.
- Generación de material de previsualización en estudios de animación: clips de 5 segundos como referencias de movimiento y composición antes de producir secuencias más largas con modelos mayores.
- Evaluación comparativa de modelos T2V: al ser una cuantización de un modelo de casi 20 000 millones de parámetros con licencia MIT, sirve como referencia abierta en estudios comparativos de generación de vídeo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: aproximadamente 10-12 GB para Q4_K_S (10,1 GB de pesos más overhead de activaciones y VAE); en torno a 20-22 GB para Q8_0, float8_e4m3fn e int8 tensorwise (18,0 GB de pesos más overhead). Estimaciones orientativas, no publicadas por el autor.
- GPU recomendadas: RTX 4090 (24 GB) para Q8_0 e int8; RTX 4080/4070 Ti Super (16 GB) para Q4_K_S; A100 o H100 para despliegues concurrentes o mayor resolución.
- Cabe en GPU de consumo: sí, Q4_K_S en GPUs de 12-16 GB; las variantes de 18 GB requieren 24 GB o más.
- Opciones de despliegue: ComfyUI (safetensors `-comfy`), llama.cpp y runtimes compatibles con GGUF, y Diffusers manteniendo el repositorio original como modelo y pasando el archivo de cuantización por la opción del componente correspondiente.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Kandinsky-5.0-T2V-Pro-sft-5s-GGUF (esta ficha) | 19,3 B | no disponible | MIT | GGUF y safetensors cuantizados | Cuantización post-entrenamiento del modelo Kandinsky 5.0 Pro |
| kandinskylab/Kandinsky-5.0-T2V-Pro-sft-5s-Diffusers | 19,3 B | no disponible | MIT | Diffusers, precisión completa | Modelo base sin cuantizar; mayor huella de memoria |
| Otros modelos T2V abiertos | no disponible | no disponible | no disponible | no disponible | No se dispone de datos verificados en la información proporcionada |

## Limitaciones y advertencias

- La cuantización introduce pérdida de fidelidad respecto a los pesos originales; Q4_K_S es la variante con mayor degradación potencial y Q8_0/float8/int8 las más fieles.
- El modelo genera clips de 5 segundos; no se documenta soporte para duraciones mayores.
- No hay información sobre sesgos del modelo base ni sobre su comportamiento multilingüe; los idiomas soportados figuran como no disponibles.
- Riesgo de alucinación visual: como todo modelo generativo, puede producir contenido incoherente o no solicitado, especialmente con prompts ambiguos.
- La licencia MIT del modelo base se aplica a estos pesos según el autor; conviene verificar los términos del repositorio original antes de un uso comercial.
- El repo ocupa 70,1 GB en total por incluir todas las variantes; descargar solo el archivo necesario.
- Para usar los GGUF o safetensors cuantizados hay que mantener el repositorio original como modelo y pasar el archivo de cuantización por la opción del componente correspondiente, de modo que la configuración siga procediendo del repositorio.
- No se han publicado benchmarks ni métricas de latencia, por lo que el rendimiento real debe validarse en el hardware objetivo.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Teriks/Kandinsky-5.0-T2V-Pro-sft-5s-GGUF
- Modelo base: https://huggingface.co/kandinskylab/Kandinsky-5.0-T2V-Pro-sft-5s-Diffusers
- Herramienta de cuantización dgenerate: https://github.com/Teriks/dgenerate
