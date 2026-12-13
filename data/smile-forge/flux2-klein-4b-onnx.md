# smile-forge/flux2-klein-4b-onnx

## Resumen

FLUX.2 [klein] 4B para ONNX Runtime es una conversión a ONNX del modelo de difusión FLUX.2-klein-4B de Black Forest Labs, publicada por el usuario smile-forge. El paquete descompone el modelo original en cuatro grafos ONNX independientes (codificador de prompt, denoisador, codificador de imagen y decodificador VAE) pensados para ejecutarse con ONNX Runtime 1.30 o superior y su execution provider de CUDA. El objetivo declarado es servir de backend al host de IA del proyecto Nexaflow, que los invoca desde C#.

El modelo resuelve dos tareas principales: generación de imágenes a partir de texto y edición de imágenes guiada por instrucciones, incluyendo combinación de varias imágenes y repintado restringido a una máscara. Al estar destilado, funciona sin guidance y con solo cuatro pasos de muestreo Euler, lo que reduce el coste de inferencia. La conversión conserva la precisión del original mediante técnicas como ramas en fp16 sobre flujos residuales en fp32 y pesos de 8 bits con MatMulNBits.

La relevancia de esta ficha es doble: por un lado, permite ejecutar un modelo de edición de imágenes de última generación en infraestructura propia sin depender de PyTorch ni de diffusers; por otro, documenta con detalle las decisiones de conversión y las métricas de fidelidad (PSNR) frente a las pipelines originales, lo que facilita evaluar si la conversión es apta para producción.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer de flujo rectificado (rectified-flow) con codificador de prompt Qwen3-4B truncado a 27 capas y VAE con parcheado 2×2 |
| Parámetros totales | no disponible (el modelo base se denomina 4B; el repo ocupa 8,7 GB) |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | 512 tokens de prompt (fijo en el grafo del codificador) |
| Tipos de cuantización | Pesos de 8 bits (MatMulNBits, bloques de 32, simétrico) en codificador y denoisador; fp16 en VAE; aritmética fp32 en codificador y fp16 en denoisador y VAE |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (cuatro grafos: encoder, denoiser, picture-encoder, decoder) |

## Arquitectura y entrenamiento

La conversión mantiene la arquitectura del modelo original: un transformer de flujo rectificado que opera sobre latentes de 128 canales, alimentado por un codificador de prompt basado en Qwen3-4B del que se conservan las salidas de las capas 9, 18 y 27, y un VAE que aplica parcheado 2×2 y normalización por lotes internamente. El proceso de conversión usa `torch.onnx.export` y preserva la aritmética del modelo PyTorch salvo donde es imprescindible: los flujos residuales de los bloques single-stream se mantienen en fp32 porque alcanzan 1,03×10⁵, fuera del rango de fp16, mientras que las ramas se ejecutan en fp16. El embedder de timestep, las modulaciones, las normas, las posiciones rotatorias y la proyección de salida permanecen en fp32, y los ángulos rotatorios se calculan con tablas en fp64 como hace diffusers.

El entrenamiento original (número de tokens, composición del dataset, uso de RLHF o DPO) no se detalla en la información disponible; solo se indica que el modelo está destilado y que por ello no requiere guidance. La innovación técnica destacable de esta conversión es el uso de atención fusionada mediante `com.microsoft.MultiHeadAttention`, que evita materializar la matriz completa de puntuaciones token a token, y la integración del parcheado y la normalización del VAE dentro de los grafos de imagen, de modo que el llamante solo maneja latentes de 128 canales.

## Capacidades

- Generación de imágenes a partir de texto (text-to-image) con un solo paso de muestreo de cuatro iteraciones Euler.
- Edición de imágenes por instrucción: cambio de estilo, conversión a otro momento del día, modificación de contenido.
- Combinación de varias imágenes de referencia en una sola generación (hasta tres imágenes de entrada según los requisitos de memoria reportados).
- Repintado restringido a máscara (inpainting): solo se regeneran las regiones donde la máscara vale 0.
- Expansión de bordes de la imagen (outpainting).
- Codificación de prompt mediante plantilla de chat de Qwen3 con etiquetas think desactivadas.
- No se documentan capacidades de tool calling, agentes, audio ni visión general más allá del codificador de imagen del VAE.

## Casos de uso

- Edición por instrucción en producción: el grafo `denoiser` acepta latentes ruidosos, posiciones e imagen de referencia, de modo que un servicio puede transformar una foto (por ejemplo, convertirla a nocturna o a acuarela) con cuatro pasos y sin guidance, reduciendo la latencia frente a pipelines de difusión convencionales.
- Repintado con máscara para retoque fotográfico: el flujo descrito reinyecta los latentes originales en las zonas donde la máscara vale 0 tras cada paso, lo que permite eliminar objetos o rellenar huecos manteniendo el resto de la imagen intacto (PSNR de 31-43 dB frente a la pipeline de referencia).
- Expansión de encuadre para adaptar imágenes a relaciones de aspecto: el modo de outpainting permite ampliar bordes de una foto para encajar en formatos de redes sociales o impresión, con una fidelidad reportada de 26 dB PSNR respecto a diffusers.
- Composición de varias referencias: con hasta tres imágenes de entrada el denoiser asigna posiciones distintas a cada una, lo que sirve para integrar un objeto de una foto en otra escena (el ejemplo del perro de una segunda imagen insertado en la primera).
- Backend de IA en aplicaciones de escritorio o .NET: al ser grafos ONNX invocables desde C#, encaja en hosts como Nexaflow para ofrecer generación y edición de imágenes sin dependencia de PyTorch ni de un servidor Python.
- Generación de imágenes en infraestructura con CUDA: cualquier servicio que ya ejecute ONNX Runtime 1.30+ con el execution provider CUDA puede desplegar los cuatro grafos y aprovechar la cuantización de 8 bits para reducir el uso de VRAM.
- Prototipado de pipelines de edición por lotes: la separación en cuatro grafos permite cachear el codificador de prompt (3,8 GB) entre peticiones y reutilizar solo el denoisador y el VAE por imagen, optimizando el throughput en servidores con varias GPUs.

## Benchmarks y rendimiento

La model card reporta métricas de fidelidad (PSNR) frente a las pipelines de diffusers en bf16 partiendo del mismo ruido, no benchmarks de calidad estándar:

| Tarea | PSNR frente a diffusers (bf16) |
|---|---|
| Edición de imagen 1024² (cambio a noche, acuarela, composición) | 30-37 dB |
| Relleno bajo máscara | 31-43 dB |
| Expansión de bordes | 26 dB |
| Generación desde prompt sin referencia | 18 dB |
| Decodificador frente a VAE en fp32 | 63 dB |
| Codificador de prompt frente a Qwen3 en fp32 | comparable al codificador bf16 de la pipeline |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible, ya que se trata de un modelo de imagen.

## Requisitos de hardware

- VRAM en pico por componente (imagen de un megapíxel, sin memory pattern y con arena CUDA de crecimiento dinámico): codificador de prompt 4,9 GiB; codificador de imagen 2,0 GiB; decodificador 4,8 GiB.
- Denoisador: 7,3 GiB generando desde prompt, 9,6 GiB con una imagen de referencia, 10,7 GiB con dos y 13,4 GiB con tres.
- GPU recomendadas: RTX PRO 6000 para el escenario medido (aproximadamente un segundo por imagen); se requiere una GPU con soporte CUDA y suficiente VRAM para el grafo del denoisador en el modo de edición elegido.
- No se confirma que quepa en GPUs de consumo con 8-12 GB en el modo de tres imágenes; en modo texto-a-imagen el denoisador (7,3 GiB) más el codificador (4,9 GiB) supera los 12 GB si se mantienen ambos residentes.
- Opciones de despliegue: ONNX Runtime 1.30 o superior con execution provider CUDA; el autor lo integra en Nexaflow desde C#. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este formato.
- Latencia: aproximadamente un segundo por imagen de un megapíxel en RTX PRO 6000 según la model card; no se reporta throughput agregado.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto de prompt | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| FLUX.2-klein-4b-onnx (este) | ~4B (base) | 512 tokens | ONNX (4 grafos) | Apache-2.0 | Conversión optimizada para ONNX Runtime CUDA, pesos 8 bits |
| black-forest-labs/FLUX.2-klein-4B | ~4B | 512 tokens | PyTorch/diffusers | Apache-2.0 | Modelo original; referencia de fidelidad de la conversión |
| Otras conversiones ONNX de modelos de difusión | no disponible | no disponible | ONNX | variable | No se dispone de datos comparativos en la información proporcionada |

No se dispone de información sobre alternativas comparables en la documentación aportada más allá del propio modelo base.

## Limitaciones y advertencias

- La generación desde prompt sin imagen de referencia presenta solo 18 dB PSNR frente a la pipeline original, con detalles desplazados; no es una réplica exacta de diffusers.
- El prompt está limitado a 512 tokens y se trunca o rellena con el token de fin de texto; prompts más largos pierden información.
- Las dimensiones de imagen deben ser múltiplos de 16 y el modelo está pensado para resoluciones dentro de un megapíxel.
- Requiere ONNX Runtime 1.30 o superior con el execution provider CUDA; no funciona con otros backends sin conversión adicional.
- El consumo de VRAM del denoiser crece con el número de imágenes de referencia (hasta 13,4 GiB con tres), lo que puede impedir su uso en GPUs de consumo en ese modo.
- No se documentan sesgos, riesgos de alucinación visual ni limitaciones idiomáticas del codificador de prompt; no disponible.
- Aunque la licencia es Apache-2.0, el uso comercial debe verificar las condiciones del modelo base y de los componentes (Qwen3-4B, VAE) incluidos en la conversión.
- El repositorio no registra descargas ni likes en el momento de la consulta, por lo que no hay evidencia de validación por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/smile-forge/flux2-klein-4b-onnx
- Modelo base: https://huggingface.co/black-forest-labs/FLUX.2-klein-4B
- Proyecto Nexaflow: https://github.com/smile-forge/nexaflow
