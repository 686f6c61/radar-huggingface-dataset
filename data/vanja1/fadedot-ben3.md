# Vanja1/fadedot-ben3

## Resumen

fadedot-ben3 es una exportación a ONNX del modelo de segmentación de imagen PramaLLC/BEN3, publicada por el usuario Vanja1 en Hugging Face. Su propósito es ejecutar eliminación de fondo (background removal) directamente en el navegador mediante ONNX Runtime Web, empleando WebGPU para aceleración por GPU o WebAssembly como alternativa en CPU. El modelo recibe una imagen RGB de 1024x1024 píxeles y devuelve una máscara de probabilidad de primer plano utilizable como canal alfa.

El modelo base, BEN3, es un generador de segmentación de alta calidad que integra su propia normalización ImageNet, una función sigmoide y un cabezal de calidad que selecciona la mejor de tres máscaras generadas, replicando el código de inferencia original. Esta exportación conserva esa lógica completa dentro del grafo ONNX, de modo que el consumidor solo necesita alimentar la imagen y escalar la máscara resultante al tamaño original.

La relevancia de esta ficha radica en que permite llevar un modelo de segmentación de 1024x1024 a aplicaciones web sin servidor, con pesos en fp16 de 207 MB y una diferencia media de aproximadamente 0,06/255 respecto al modelo PyTorch en fp32. La licencia es dual: MIT para BEN3 y DINOv3 License para los pesos derivados del codificador DINOv3, lo que condiciona su uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Generador de segmentación BEN3 con codificador DINOv3 ViT-B/16, exportado a ONNX |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, entrada fija de 1024x1024) |
| Tipos de cuantizacion | fp16 (pesos), con LayerNormalization y Softmax en fp32 |
| Idiomas soportados | no disponible (modelo de imagen, sin procesamiento de texto) |
| Licencia | MIT para BEN3 y DINOv3 License para los pesos del codificador (licencia combinada mit-and-dinov3) |
| Formato de pesos | ONNX (207 MB) |

## Arquitectura y entrenamiento

La arquitectura subyacente es BEN3, un generador de segmentación de imagen que emplea como codificador un Vision Transformer DINOv3 ViT-B/16 de Meta. El modelo produce tres máscaras candidatas y un cabezal de calidad selecciona la mejor de ellas, integrándose todo el pipeline (normalización ImageNet, sigmoide y selección de máscara) en el grafo ONNX exportado. La entrada es un tensor float32 de forma [1, 3, 1024, 1024] con valores RGB en el rango 0..1, y la salida es una máscara float32 de forma [1, 1, 1024, 1024] con probabilidad de primer plano en 0..1.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO, ya que la model card de esta exportación no detalla el proceso de entrenamiento del modelo base. La innovación técnica destacable es la exportación a fp16 con capas de normalización y softmax mantenidas en fp32 para evitar máscaras planas en WebGPU, logrando una diferencia media de aproximadamente 0,06/255 frente al modelo PyTorch en fp32.

## Capacidades

- Segmentación de imagen y eliminación de fondo: genera una máscara de primer plano utilizable como canal alfa.
- Entrada de imagen RGB de 1024x1024 píxeles con normalización ImageNet integrada en el modelo.
- Selección automática de la mejor máscara entre tres candidatas mediante un cabezal de calidad.
- Ejecución en navegador con ONNX Runtime Web, tanto en WebGPU como en WebAssembly (CPU).
- Precisión fp16 con capas críticas en fp32 para estabilidad numérica.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingües, al ser un modelo puramente visual.
- No dispone de modo thinking, visión general, audio ni generación de texto.

## Casos de uso

- Eliminación de fondo en aplicaciones web sin servidor: el modelo se ejecuta en el navegador con ONNX Runtime Web y WebGPU, procesando imágenes de 1024x1024 y devolviendo una máscara alfa que se puede componer sobre un lienzo o exportar como PNG con transparencia.
- Editor de fotos online: integración en herramientas de recorte y sustitución de fondo para retratos y productos, aprovechando la máscara de probabilidad para suavizar bordes y refinar el alfa.
- Generación de avatares y fotos de perfil: eliminación automática del fondo en flujos de registro de usuario o personalización de perfiles, con procesamiento local que evita enviar imágenes a un servidor.
- Comercio electrónico: extracción de productos sobre fondo blanco o transparente para fichas de catálogo, usando la máscara para recortar y estandarizar imágenes de 1024x1024.
- Herramientas de diseño gráfico en el navegador: separación de sujeto y fondo para composición en capas, con la ventaja de que el modelo corre en el cliente y no requiere infraestructura de GPU en servidor.
- Procesamiento por lotes en el cliente: aplicaciones de escritorio o web que necesitan eliminar fondos de varias imágenes sin conexión, usando la variante WebAssembly en CPU cuando no hay WebGPU disponible.
- Prototipado y demos interactivas: pruebas de segmentación en tiempo real en páginas web, con un peso de 207 MB que se puede cachear y cargar bajo demanda.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el modelo pesa 207 MB en fp16 y procesa entradas de 1024x1024, por lo que el consumo de memoria es moderado pero depende del backend.
- GPU recomendadas: no se especifican modelos concretos; se indica compatibilidad con WebGPU, lo que incluye GPUs integradas y dedicadas que soporten esta API en el navegador.
- Cabe en GPU de consumo: sí, siempre que el navegador y la GPU soporten WebGPU; como alternativa funciona en CPU mediante WebAssembly.
- Opciones de despliegue: ONNX Runtime Web (WebGPU o WebAssembly), ejecución en navegador; no se mencionan vLLM, llama.cpp, Ollama ni TGI, al no ser un modelo de lenguaje.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/entrada | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| fadedot-ben3 (este modelo) | no disponible | Imagen 1024x1024 | ONNX fp16 | MIT + DINOv3 | Hugging Face, 0 descargas |
| PramaLLC/BEN3 (modelo base) | no disponible | Imagen 1024x1024 | PyTorch | MIT (con codificador DINOv3) | Hugging Face |
| Otros modelos de eliminación de fondo | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento ni de especificaciones detalladas de alternativas comparables en la información proporcionada.

## Limitaciones y advertencias

- Modelo puramente visual: no procesa texto, por lo que no admite instrucciones en lenguaje natural ni capacidades multilingües.
- Entrada fija de 1024x1024: las imágenes deben redimensionarse antes de la inferencia y la máscara resultante debe escalarse al tamaño original.
- Precisión fp16: aunque se mantienen LayerNormalization y Softmax en fp32, existe una diferencia media de aproximadamente 0,06/255 respecto al modelo fp32, lo que puede afectar a bordes finos.
- Riesgo de máscaras planas en WebGPU si no se respeta la configuración fp16/fp32 documentada.
- Licencia dual: el uso comercial está condicionado por la DINOv3 License aplicable a los pesos del codificador, además de la MIT de BEN3; es necesario revisar ambos textos antes de desplegar en producción.
- Sin datos publicados de sesgos, robustez o rendimiento en benchmarks; no se recomienda asumir calidad uniforme en todo tipo de imágenes.
- Repositorio con 0 descargas y 0 likes, creado y actualizado en diciembre de 2026, sin validación comunitaria conocida.
- No se especifican requisitos mínimos de hardware ni latencias, lo que dificulta planificar el despliegue.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Vanja1/fadedot-ben3
- Modelo base PramaLLC/BEN3: https://huggingface.co/PramaLLC/BEN3
- Licencia DINOv3: https://huggingface.co/Vanja1/fadedot-ben3/blob/main/LICENSE-DINOv3.md
