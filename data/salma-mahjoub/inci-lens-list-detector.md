# salma-mahjoub/inci-lens-list-detector

## Resumen

`inci-lens-list-detector` es un modelo de deteccion de objetos basado en Faster R-CNN (torchvision, ResNet-50 FPN v2) desarrollado por Salma Mahjoub. Su tarea es localizar la lista de ingredientes (INCI) en fotografias de la parte trasera de productos cosmeticos, actuando como primer eslabon de la cadena `inci-lens`, que despues lee el texto con un modelo OCR (trocr-base) y lo cruza con nombres oficiales INCI para describir cada ingrediente.

El modelo resuelve un problema concreto de vision por computador aplicada al sector cosmetico: aislar la region de la etiqueta que contiene la lista de ingredientes antes de aplicar OCR, lo que reduce errores de lectura y acelera el pipeline. Se distribuye como un `state_dict` de PyTorch de una unica clase (la lista de ingredientes), con un tamano de repositorio de 0,2 GB, y se publica bajo licencia BSD-3-Clause, la misma que torchvision.

Es relevante porque demuestra un pipeline completo de extremo a extremo (deteccion, OCR y normalizacion INCI) con modelos ligeros y desplegables en CPU, orientado a consumidores y desarrolladores que quieran analizar composiciones de productos cosmeticos a partir de una foto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Faster R-CNN con backbone ResNet-50 FPN v2 (torchvision) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de vision; el OCR posterior determina el idioma) |
| Licencia | BSD-3-Clause |
| Formato de pesos | PyTorch `state_dict` (`best.pt`) |

## Arquitectura y entrenamiento

El detector emplea Faster R-CNN con un backbone ResNet-50 FPN v2 de torchvision, configurado para una unica clase: la lista de ingredientes. El modelo se carga mediante `inci_lens.detection.rcnn.build_model(pretrained=False)` y `load_state_dict(torch.load("best.pt", map_location="cpu"))`, segun indica la model card.

Los datos de entrenamiento provienen de fotografias de productos capilares de Open Beauty Facts, segun la model card. No se especifica el numero de imagenes de entrenamiento, el numero de epocas, la resolucion de entrada ni si se aplico aumento de datos. La evaluacion se realizo sobre 80 fotografias anotadas manualmente nunca usadas en entrenamiento, con puntuacion COCO-style mAP a confianza 0,25. No se menciona ninguna innovacion tecnica adicional (decodificacion especulativa, attention linear, etc.) porque no aplica a este tipo de modelo.

## Capacidades

- Deteccion de la region de la lista de ingredientes en fotografias de la parte trasera de productos cosmeticos.
- Deteccion de una unica clase (la lista INCI), con salida de cajas delimitadoras.
- Integracion como primer paso de un pipeline de tres etapas: deteccion, OCR y normalizacion INCI.
- Ejecucion en CPU mediante `map_location="cpu"` en la carga de pesos.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingues propias, ya que es un modelo de vision por computador.
- No dispone de modo de razonamiento ni etiquetas think.

## Casos de uso

- Analisis de composiciones cosmeticas para consumidores: el detector localiza la lista de ingredientes en una foto del envase y la pasa al OCR de la cadena `inci-lens` para obtener los nombres INCI y sus descripciones.
- Aplicaciones moviles de escaneo de productos: al ejecutarse en CPU, el modelo puede integrarse en una app que procese la foto en el dispositivo antes de enviar solo el recorte de la etiqueta al servidor.
- Control de calidad en comercio electronico: verificar automaticamente que las fotos de producto subidas por vendedores incluyen una lista de ingredientes legible y bien encuadrada.
- Catalogacion y enriquecimiento de bases de datos de productos: extraer la lista INCI de fotografias de inventario para poblar fichas de producto en bases como Open Beauty Facts.
- Investigacion sobre formulaciones cosmeticas: procesar lotes de fotos de envases para comparar ingredientes entre productos de forma semiautomatica.
- Accesibilidad: ayudar a personas con dificultades de vision a localizar y leer la lista de ingredientes de un producto mediante una foto.
- Pipeline de demostracion educativa: servir como ejemplo de cadena deteccion-OCR-normalizacion desplegable en Hugging Face Spaces, como el demo publicado por la autora.

## Benchmarks y rendimiento

Resultados declarados por la autora sobre 80 fotografias anotadas manualmente nunca usadas en entrenamiento (COCO-style mAP, confianza 0,25). Los valores no estan verificados de forma independiente (`verified: false`).

| Medida | Valor |
|---|---|
| mAP50 | 0,916 |
| mAP50-95 | 0,669 |
| Precision | 0,779 |
| Recall | 0,925 |

En la cadena completa evaluada sobre 14 fotografias de desarrollo, 10 obtienen una caja bien colocada (solapamiento de 0,7 o mas con la anotada a mano), una no obtiene caja y tres obtienen un area incorrecta.

No se han publicado resultados de benchmarks comparativos con otros modelos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el repositorio ocupa 0,2 GB y la carga se documenta en CPU con `map_location="cpu"`, por lo que la huella de memoria es reducida.
- GPU recomendadas: no se especifican; al ser un Faster R-CNN con ResNet-50 FPN v2, cabe en GPUs consumer como RTX 3060, RTX 4070 o RTX 4090, y funciona en CPU.
- Cabe en GPU consumer: si, segun el tamano del repositorio y la carga documentada en CPU.
- Opciones de despliegue: PyTorch nativo (carga del `state_dict` con el codigo de `inci-lens`); no se documentan exportaciones a ONNX, TorchScript ni integraciones con vLLM, llama.cpp, Ollama o TGI, que no aplican a este tipo de modelo.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se han publicado comparativas con modelos similares en la informacion disponible. Como referencia estructural, el modelo se apoya en la implementacion de Faster R-CNN de torchvision (ResNet-50 FPN v2), por lo que su rendimiento base es el de esa arquitectura, especializada aqui en una unica clase mediante ajuste fino.

| Modelo | Arquitectura | Clases | Licencia | Disponibilidad |
|---|---|---|---|---|
| inci-lens-list-detector | Faster R-CNN ResNet-50 FPN v2 | 1 (lista INCI) | BSD-3-Clause | Hugging Face |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Entrenado solo con fotografias de productos capilares de Open Beauty Facts; otros tipos de producto pueden no funcionar correctamente.
- Otros alfabetos distintos del usado en el entrenamiento pueden degradar el rendimiento.
- Fotografias muy borrosas pueden impedir la deteccion correcta.
- La caja delimitadora puede incluir texto adyacente a la lista de ingredientes.
- Riesgo de alucinacion no aplica como tal (es un detector), pero si de falsos positivos y cajas mal colocadas: en la evaluacion de la cadena completa, 3 de 14 fotos obtuvieron un area incorrecta y 1 no obtuvo caja.
- Las metricas declaradas no estan verificadas de forma independiente (`verified: false`).
- Restricciones de licencia: BSD-3-Clause permite uso comercial con atribucion; las fotografias de entrenamiento provienen de contribuyentes de Open Beauty Facts y sus licencias se detallan en el repositorio del proyecto.
- El modelo solo detecta la region; la lectura del texto requiere el modelo OCR complementario de la cadena `inci-lens`.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/salma-mahjoub/inci-lens-list-detector
- Modelo OCR complementario (trocr-base): https://huggingface.co/salma-mahjoub/inci-lens-trocr-base
- Demo de la cadena completa: https://huggingface.co/spaces/salma-mahjoub/inci-lens-demo
- Repositorio del proyecto: https://github.com/salma-mahjoub/inci-lens
- Open Beauty Facts: https://world.openbeautyfacts.org/
