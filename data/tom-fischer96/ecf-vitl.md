# tom-fischer96/ecf-vitl

## Resumen

ECF-ViT-L/16 (Emergent Canonical Frame) es un modelo de visión por computador para la estimación de la pose de objetos rígidos a partir de una única imagen RGB. Lo desarrollan Tom Fischer, Martin Sundermeyer, Adam Kortylewski y Eddy Ilg, y se publica en Hugging Face bajo el identificador `tom-fischer96/ecf-vitl`, asociado al paper arXiv:2606.30058.

El modelo parte de un backbone DINOv3 ViT-L/16 al que se añade un adaptador LoRA de rango 8 y un decodificador de correspondencias que predice una máscara de primer plano y emparejamientos píxel-a-cubo. La pose de cámara se obtiene después ajustando un problema PnP con PoseLib. Se entrenó sobre secuencias de vídeo de uCO3D.

Su relevancia radica en que resuelve la estimación de pose sin necesidad de CAD ni de un modelo 3D específico por objeto, aprendiendo un marco canónico emergente a partir de datos de vídeo, y en que reutiliza un backbone de propósito general (DINOv3) con un ajuste paramétrico mínimo (LoRA de rango 8).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Backbone DINOv3 ViT-L/16 con LoRA de rango 8 y decodificador de correspondencias; ajuste de pose con PnP (PoseLib) |
| Parametros totales | no disponible (el checkpoint pesa 1,5 GB en el repositorio) |
| Parametros activos | no aplica (no es un modelo MoE) |
| Longitud de contexto | no aplica (modelo de visión; entrada de imagen de 256 × 256 píxeles) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no aplica (modelo de visión, sin capacidades de lenguaje) |
| Licencia | DINOv3 License (etiqueta `other`, `license_name: dinov3`); el código original del proyecto es MIT |
| Formato de pesos | PyTorch (`ecf-vitl.pt`); el repositorio ocupa 1,5 GB |
| Entrada | Imagen RGB de 256 × 256; opcionalmente un `bbox=(left, top, right, bottom)` para escenas con varios objetos |
| Salida | Máscara de primer plano, correspondencias píxel-a-cubo, rotación, traslación e `inlier_ratio` de PnP |
| Hardware soportado | CPU y CUDA |
| Campo de visión horizontal por defecto | 60° |
| SHA-256 del checkpoint | `ecff528aa5fbd3d5c2f73c4196752f4fcc4e0c538553a5c0fba8ed62cb6e6950` |

## Arquitectura y entrenamiento

El modelo emplea un transformer de visión (ViT-L/16) preentrenado por Meta como DINOv3, adaptado mediante LoRA de rango 8. Sobre ese backbone se acopla un decodificador de correspondencias que produce, para cada píxel de la imagen de entrada (256 × 256), una máscara de primer plano y una correspondencia hacia las caras de un cubo canónico. La pose final no se regresa de forma directa: se estima ajustando una transformación PnP con PoseLib a partir de las correspondencias predichas, lo que aporta una etapa geométrica explícita y un indicador de calidad (`inlier_ratio`).

El entrenamiento se realizó sobre secuencias de vídeo del conjunto uCO3D. La model card no detalla el número de tokens, la composición exacta del dataset ni si se aplicaron etapas de RLHF o DPO (no aplicables en un modelo de visión de este tipo). La innovación principal es el concepto de marco canónico emergente: el modelo aprende un sistema de referencia propio del objeto, con una ambigüedad de cubo de 24 pliegues, en lugar de depender de ejes semánticos anotados manualmente. El checkpoint de inferencia contiene todos los pesos sin estado del optimizador, y Torch Hub descarga el código de la arquitectura DINOv3 fijado en la primera ejecución.

## Capacidades

- Estimación de pose de objetos rígidos (rotación y traslación) a partir de una sola imagen RGB.
- Predicción de máscara de primer plano del objeto.
- Predicción de correspondencias píxel-a-cubo canónico.
- Ajuste geométrico de la pose mediante PnP con PoseLib y cálculo de la fracción de inliers.
- Soporte de escenas con varios objetos mediante el paso de un cuadro delimitador (`bbox`) para aislar un objeto.
- Inferencia en CPU y en GPU CUDA.
- Visualización de resultados mediante `result.visualize().save(...)`.
- No soporta generación de texto, tool calling, agentes, razonamiento multi-paso ni capacidades multilingües: es un modelo exclusivamente de visión.

## Casos de uso

- Robótica de manipulación: estimar la pose de un objeto rígido antes de planificar una prensión, usando una sola imagen de la cámara del brazo y el `bbox` del objeto detectado por un detector previo.
- Realidad aumentada: superponer contenido virtual sobre un objeto físico en una imagen o vídeo, aprovechando la rotación y traslación estimadas y la máscara de primer plano para ocluir correctamente el contenido virtual.
- Control de calidad en línea de producción: verificar la orientación de piezas en una cinta transportadora a partir de imágenes de una cámara calibrada, usando intrínsecos de imagen completa para obtener poses métricamente consistentes.
- Etiquetado automático de datos 3D: generar poses iniciales para anotar secuencias de vídeo y acelerar la construcción de datasets de pose, con el `inlier_ratio` como filtro de calidad para descartar estimaciones poco fiables.
- Navegación y agarre en logística: localizar y orientar paquetes o componentes en un contenedor desordenado, aislando cada objeto con su cuadro delimitador y descartando poses con baja fracción de inliers.
- Reconstrucción y seguimiento multi-vista: inicializar o refinar un pipeline de estructura a partir del movimiento (SfM) o de seguimiento de objeto, usando las correspondencias píxel-a-cubo como restricciones geométricas.
- Evaluación de percepción en investigación: servir como línea base reproducible para comparar métodos de estimación de pose de objetos rígidos sobre uCO3D, con checkpoint y código versionados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- El repositorio del checkpoint ocupa 1,5 GB en disco; el modelo cabe con holgura en cualquier GPU de consumo con al menos 4-6 GB de VRAM en precisión completa, aunque no se especifica el consumo exacto en la información disponible.
- Soporta ejecución en CPU y en CUDA según la model card.
- GPU recomendadas: no disponible de forma explícita; por tamaño del backbone ViT-L/16, una RTX 4090, A100 o H100 permiten inferencia por lotes con baja latencia, pero no se publican cifras.
- Cabe en GPU de consumo (por ejemplo, RTX 3060 o superiores) al tratarse de un ViT-L/16 con entrada de 256 × 256; no se confirma el requisito mínimo de VRAM.
- Opciones de despliegue: paquete Python `emergent-canonical-frame` instalado desde el repositorio de GitHub en la etiqueta `v0.1.0`, junto con `huggingface_hub` para descargar el checkpoint; requiere PyTorch. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplicables a un modelo de visión de este tipo).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de datos de rendimiento de este modelo ni de alternativas evaluadas en la misma información, por lo que la comparación cuantitativa no está disponible. A modo orientativo, los enfoques comparables en estimación de pose de objetos rígidos a partir de una imagen son métodos basados en correspondencias con backbones de visión autosupervisados (familia DINO/DINOv2/DINOv3) y métodos de pose fundacional como FoundationPose u OnePose, pero no se han proporcionado cifras que permitan compararlos con ECF-ViT-L/16.

| Modelo | Parametros | Contexto/entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ECF-ViT-L/16 | no disponible (repo de 1,5 GB) | Imagen 256 × 256 | no disponible | DINOv3 License | Hugging Face (`tom-fischer96/ecf-vitl`) |
| Alternativas | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- La rotación estimada mapea el marco canónico aprendido al marco de cámara OpenCV; ese marco tiene una ambigüedad de cubo de 24 pliegues y puede no coincidir con los ejes semánticos del objeto.
- La traslación usa la diagonal del cubo canónico como unidad y no es una distancia métrica.
- El campo de visión horizontal por defecto es de 60°; para imágenes calibradas y sin distorsión deben usarse los intrínsecos de la imagen completa.
- La oclusión, el desorden en la escena, unos intrínsecos inexactos y los objetos simétricos pueden producir poses poco fiables.
- La fracción de inliers del PnP no es una medida calibrada de la precisión de la pose.
- El checkpoint incluye los pesos de DINOv3 de Meta; la distribución y el uso están sujetos a la DINOv3 License, que es una licencia `other` con condiciones específicas que deben revisarse antes de un uso comercial. El código original del proyecto es MIT.
- No se han publicado resultados de benchmarks ni métricas de precisión en la información disponible, por lo que no hay evidencia cuantitativa de rendimiento para producción.
- El modelo no procesa lenguaje ni texto: no debe emplearse en tareas de generación, razonamiento o diálogo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tom-fischer96/ecf-vitl
- Paper: https://arxiv.org/abs/2606.30058
- Código y entrenamiento: https://github.com/Fischer-Tom/Emergent-Canonical-Frame/tree/v0.1.0
- Demo interactiva: https://huggingface.co/spaces/tom-fischer96/ecf-demo
- Licencia DINOv3: https://huggingface.co/tom-fischer96/ecf-vitl/blob/main/LICENSE.md
