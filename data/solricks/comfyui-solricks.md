# SOLRICKS/comfyui-solricks

## Resumen

SOLRICKS ComfyUI es un paquete de nodos personalizados y utilidades para ComfyUI centrado en la producción de vídeo con IA, el postprocesado y la optimización de inferencia en GPU. Lo desarrolla SOLRICKS y se distribuye como repositorio de Hugging Face con licencia MIT, con un pipeline declarado de vídeo-a-vídeo. No contiene un modelo fundacional de propósito general, sino un conjunto de herramientas que se integran en flujos de trabajo de ComfyUI: seguimiento de texto en vídeo, optimizador de GPU, mejora HDR, escalado latente de vídeo, antialiasing temporal/espacial y reparación de planos.

El paquete incluye además una aplicación web independiente para ComfyUI local con descubrimiento de flujos de trabajo, selección dinámica de modelos y LoRA y generación por lotes. También aporta pesos ligeros propios (DLAANet.safetensors y DLAATexture.safetensors) entrenados sobre el dataset SOLRICKS/DLAA-Trainer para limpieza de bordes y refinado de texturas.

Su relevancia actual radica en que cubre tareas de cadena de producción de vídeo generativo que suelen quedar fuera de los nodos estándar de ComfyUI: restauración guiada por referencia de texto y logotipos, escalado en espacio latente con refinado LoRA, exportación HDR10 y optimización de memoria y tiempo de muestreo con kernels Triton.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (conjunto de nodos y utilidades para ComfyUI; incluye modelos ligeros propios DLAANet y DLAATexture) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (el nodo Safety Checker realiza comprobaciones multilingües de prompts) |
| Licencia | MIT para el código de los nodos; los pesos descargados por separado conservan sus licencias respectivas (el refinador H3 sigue la MiniMax H3 Community License) |
| Formato de pesos | safetensors (DLAANet.safetensors, DLAATexture.safetensors) |

## Arquitectura y entrenamiento

El repositorio no documenta una arquitectura de modelo fundacional ni detalles de entrenamiento de un LM o difusor base. Lo que describe es un conjunto de componentes de inferencia y postprocesado para ComfyUI: un optimizador de GPU con computación adaptativa, kernels Triton y gestión de memoria consciente de la VRAM; un módulo TrueHDR con contraste adaptativo, refinado de detalle, estabilización temporal y gestión híbrida de memoria; un escalador en espacio latente con fragmentación temporal y teselado espacial; y un módulo de antialiasing temporal y espacial (TAA + DLAA) que reduce parpadeo, shimmer y bordes dentados a la resolución original.

Los pesos propios del repositorio son dos safetensors ligeros: DLAANet.safetensors para limpieza de bordes y DLAATexture.safetensors para refinado opcional de texturas. La model card indica que son una implementación independiente en PyTorch, sin dependencias del SDK propietario DLAA o DLSS de NVIDIA, y que se entrenaron sobre el dataset SOLRICKS/DLAA-Trainer. No se especifican número de tokens, composición del dataset, ni si hubo RLHF o DPO (no aplica a este tipo de componentes). El nodo de text tracking emplea seguimiento adaptativo de superficies, reconstrucción de impresión y protección frente a oclusiones; el optimizador de GPU reporta hasta un 32,6 % menos de tiempo de pared de muestreo en pruebas en caliente con MiniMax H3.

## Capacidades

- Seguimiento de texto en vídeo: restauración guiada por referencia de texto, logotipos y etiquetas de producto en vídeos generados por IA, con seguimiento adaptativo de superficies y protección frente a oclusiones.
- Optimización de inferencia en GPU: nodo GPU Optimizer con modos Fast (por defecto), Optimize y Monitor; computación adaptativa y gestión de memoria consciente de VRAM.
- Mejora de vídeo TrueHDR: contraste adaptativo, refinado de detalle y estabilización temporal, con exportación SDR y HDR10 (BT.2020, ST.2084 PQ, HEVC Main 10).
- Escalado de vídeo MiniMax H3: escalado en espacio latente con refinado LoRA H3, fragmentación temporal, teselado espacial y soporte de audio.
- Antialiasing de vídeo: TAA y DLAA temporal/espacial para reducir parpadeo, shimmer y bordes dentados.
- Reparación de planos (Shot Repair): detección de deriva de identidad facial y reparación de defectos confirmados en secuencias cortas.
- Comprobación de seguridad de prompts: Safety Checker basado en CPU con comprobaciones multilingües de texto.
- GB10-Attn (Beta): integración nativa de Sol-Attn en sistemas NVIDIA GB10 compatibles.
- Aplicación web independiente: descubrimiento de flujos de trabajo, selección dinámica de modelos y LoRA y generación por lotes sobre ComfyUI local.
- No se documentan capacidades de generación de texto, razonamiento, código, matemáticas, tool calling ni agentes.

## Casos de uso

- Restauración de etiquetas y logotipos en vídeo publicitario generado: con el nodo Video Text Tracking se puede fijar una referencia de texto o marca y aplicarla a lo largo de toda la secuencia, de modo que el texto aparezca consistente aunque cambie la perspectiva o haya oclusiones.
- Escalado de vídeo generado a resolución superior para entrega: el MiniMax H3 Upscaler permite pasar de 1376×768 a 1952×1088 en 243 fotogramas a 24 FPS mediante escalado latente con refinado LoRA y teselado espacial, sin necesidad de reentrenar el modelo base.
- Exportación de vídeo en HDR10 para plataformas o televisión: TrueHDR aplica mejora con contraste adaptativo y estabilización temporal y exporta con transferencia ST.2084 PQ, BT.2020 y HEVC Main 10, cubriendo el requisito de entrega HDR sin herramientas externas.
- Eliminación de flicker y dientes de sierra en vídeo IA: el módulo TAA + DLAA reduce los artefactos temporales y espaciales típicos de los frames generados por difusión, a la resolución original y sin reescalado.
- Aceleración de pipelines de muestreo en ComfyUI: intercalando el nodo GPU Optimizer entre Load Diffusion Model, LoRA y Sampler, se reduce el tiempo de pared de muestreo (hasta 32,6 % reportado en pruebas con MiniMax H3) y se gestiona automáticamente la memoria.
- Reparación de deriva de identidad en planos cortos: Shot Repair detecta y corrige defectos confirmados de identidad facial en secuencias cortas, útil en producción donde un parche puntual evita regenar todo el plano.
- Automatización de generación por lotes: la aplicación web independiente permite lanzar lotes de generación sobre ComfyUI local con selección dinámica de modelos y LoRA, útil para pruebas A/B y producción en serie.
- Filtrado previo de prompts: el Safety Checker en CPU realiza comprobaciones multilingües antes de lanzar la inferencia, sin consumir VRAM de la GPU.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

El único dato de rendimiento reportado por el autor es una cifra de reducción de tiempo de pared de muestreo: hasta un 32,6 % en pruebas en caliente con MiniMax H3, sujeta al hardware, la carga de trabajo y el modo de optimización.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible para el conjunto de nodos en general; depende del modelo base y de los flujos de ComfyUI que se carguen. Los pesos propios (DLAANet.safetensors y DLAATexture.safetensors) son ligeros según la model card, pero no se da cifra exacta.
- GPU recomendadas: no disponible. El GPU Optimizer soporta NVIDIA CUDA y funcionalidad limitada de AMD ROCm. GB10-Attn (Beta) requiere sistemas NVIDIA GB10 compatibles.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: ComfyUI Manager (búsqueda "SOLRICKS") o instalación manual desde GitHub; aplicación web independiente con Node.js 20+ (npm run dev).
- Latencia y throughput: no disponibles; el único dato es la reducción de hasta 32,6 % en tiempo de muestreo en pruebas con MiniMax H3.

## Comparativa con modelos similares

| Herramienta | Tipo | Contexto/Params | Licencia | Disponibilidad |
|---|---|---|---|---|
| SOLRICKS ComfyUI | Nodos ComfyUI + app web | no aplica | MIT (código); pesos con licencias propias | Hugging Face, GitHub |
| ComfyUI estándar (nodos integrados) | Interfaz y nodos base | no aplica | GPL-3.0 / según versión | GitHub |
| ComfyUI Manager | Gestor de nodos y modelos | no aplica | no disponible | GitHub |
| Topaz Video AI | Suite comercial de mejora de vídeo | no aplica | propietaria | Comercial |

No se dispone de datos de rendimiento comparativo entre estas opciones en la información proporcionada.

## Limitaciones y advertencias

- El repositorio no contiene un modelo generativo de propósito general; las capacidades descritas dependen de los modelos base de ComfyUI y de los pesos externos que el usuario descargue.
- El rendimiento y la calidad de salida del GPU Optimizer dependen del hardware, la carga de trabajo y el modo de optimización seleccionado.
- El soporte de AMD ROCm es limitado; el de NVIDIA GB10 es beta.
- Los pesos descargados por separado conservan sus licencias, en particular el refinador H3, sujeto a la MiniMax H3 Community License. Debe revisarse antes de uso comercial.
- No se documentan sesgos concretos ni riesgo de alucinación, pero la restauración de texto guiada por referencia puede producir artefactos si la referencia no coincide con el contenido del fotograma.
- No hay información sobre idiomas soportados ni sobre el alcance de las comprobaciones multilingües del Safety Checker.
- No se publican benchmarks formales ni cifras de latencia absolutas; la única cifra de rendimiento disponible es relativa y condicionada al entorno de prueba.
- El repositorio tiene 0 descargas y 4 likes en el momento de la consulta, por lo que la validación comunitaria es muy escasa.
- La app web requiere Node.js 20+ y un ComfyUI en ejecución; no es un servicio autónomo.

## Enlaces

- Hugging Face: https://huggingface.co/SOLRICKS/comfyui-solricks
- GitHub: https://github.com/SOLRICKS/comfyui-solricks
- Última release: https://github.com/SOLRICKS/comfyui-solricks/releases/latest
- Instalación: https://github.com/SOLRICKS/comfyui-solricks#installation
- Documentación GPU Optimizer: https://github.com/SOLRICKS/comfyui-solricks#gpu-optimizer
- Licencia MIT: https://github.com/SOLRICKS/comfyui-solricks/blob/main/LICENSE
- Pesos: https://huggingface.co/SOLRICKS/comfyui-solricks/tree/main
- Workflows de ejemplo: https://huggingface.co/SOLRICKS/comfyui-solricks/tree/main/workflows
- Aplicación web (ZIP): https://huggingface.co/SOLRICKS/comfyui-solricks/resolve/main/comfyui-solricks-app/comfyui-solricks-app.zip?download=true
- Setup de la app: https://huggingface.co/SOLRICKS/comfyui-solricks/blob/main/comfyui-solricks-app/README.md
- Dataset de entrenamiento: https://huggingface.co/datasets/SOLRICKS/DLAA-Trainer
- MiniMax H3 Upscaler: https://huggingface.co/SOLRICKS/MiniMax-H3-Upscaler
- Colección Visual AI Models & Tools: https://huggingface.co/collections/SOLRICKS/visual-ai-models-and-tools
- Sitio del autor: https://solricks.com/en
- Vídeo de comparación TrueHDR: https://huggingface.co/SOLRICKS/comfyui-solricks/resolve/main/TrueHDR-Comparison.mp4
