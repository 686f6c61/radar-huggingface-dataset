# thomashallock/abacus-column-counter

## Resumen

abacus-column-counter (studio-c1) es un modelo de clasificación de imágenes desarrollado por thomashallock que identifica el número de columnas (de 3 a 21) de un ábaco Studio impreso en 3D y localiza la posición de cada columna sobre una imagen rectificada del marco. Forma parte de la cadena de visión por computador de la aplicación abaci.one, situándose entre abacus-frame-finder (que detecta las esquinas del marco) y abacus-column-reader (que lee cada columna). Antes de este modelo, la aplicación asumía un número fijo de columnas según la configuración del usuario y las cortaba a intervalos regulares; con él, cualquier impresión Studio se corta sobre sus ranuras reales.

Técnicamente es una red convolucional de 2,95 millones de parámetros (2.948.133 exactos) exportada a TensorFlow.js con un peso de 11,8 MB, diseñada para ejecutarse en el navegador y en dispositivos móviles. Entra una imagen RGB de 96×384 píxeles y sale un vector de 212 logits: 192 bins de mapa de calor para las posiciones de las ranuras más 20 clases de recuento (3 a 21 columnas y una clase "no puedo contar"). Se entrenó desde cero exclusivamente con datos sintéticos renderizados en Blender, sin pesos preentrenados ni fotografías reales.

Su relevancia radica en que demuestra un pipeline de visión completamente sintético y ligero que funciona en el navegador con garantías de calibración: en el conjunto de test retenido nunca se equivocó con confianza (0 casos de "wrong and confident" sobre 211 imágenes), lo que permite una política de rechazo fiable cuando la certeza es baja.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CNN encoder-decoder tipo U-net con cabeza de recuento (5 niveles de encoder, stride 32; decoder a stride 2; mapa de calor 1D promediado en altura; Dense 256 → 20) |
| Parametros totales | 2.948.133 (2,95 M) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión; entrada de imagen 96×384×3) |
| Tipos de cuantizacion | float32 (fichero TF.js `studio-c1-f32`); no se documentan otras cuantizaciones |
| Idiomas soportados | no disponible (modelo de imagen, sin componente textual) |
| Licencia | Apache 2.0 |
| Formato de pesos | TensorFlow.js graph model (`model.json` + `group1-shard1of1.bin`, 11,8 MB) y Keras 3 (`.keras`, 35,7 MB) |

## Arquitectura y entrenamiento

La red es una CNN puramente convolucional con estructura encoder-decoder. Un encoder de cinco niveles con stride total 32 reduce la imagen de entrada a un mapa de características profundo; un decoder U-net lo devuelve a stride 2. A partir de ahí se genera un mapa de calor unidimensional promediado en altura (192 bins, donde el bin *b* corresponde a x = 2·b + 0,5 px en el lienzo normalizado) y una cabeza de recuento que combina las características profundas aplanadas con el perfil de anchura mediante una capa Dense de 256 unidades que produce 20 clases. Todo son capas estándar de Keras.

El entrenamiento usó 13.577 ábacos Studio renderizados (de 3 a 21 columnas) con las cuatro esquinas visibles, ponderados por count^−0,7 para evitar que los recuentos frecuentes dominasen el dataset. Las esquinas se perturbaron para imitar el error del detector de marcos, el 50 % de las imágenes se espejaron y el 6 % se rotaron un cuarto de vuelta y se etiquetaron como "no puedo contar". Se entrenó durante 40 × 400 pasos con batch 64 en Keras 3 sobre backend PyTorch, en una RTX 2080 Ti, en 67 minutos. No se usaron pesos preentrenados ni fotografías reales.

## Capacidades

- Clasificación del número de columnas de un ábaco Studio (3 a 21) a partir de una imagen rectificada del marco.
- Localización de la posición de cada ranura de columna mediante un mapa de calor de 192 bins.
- Detección de casos no fiables: clase "no puedo contar" y política de rechazo basada en umbral de probabilidad (≥ 0,95) y número de picos del mapa de calor (≥ 0,5).
- Ejecución en navegador y en dispositivo (TF.js), sin servidor.
- Entrada con esquinas exactas o procedentes del detector de marcos (tolerancia al error de localización de esquinas).
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües: es un modelo de visión de propósito único.

## Casos de uso

- Lectura de ábacos en la aplicación abaci.one: el modelo proporciona el recuento de columnas y sus posiciones para que el lector de columnas recorte correctamente cada una, sustituyendo el supuesto de recuento fijo por el recuento real de la impresión.
- Digitalización de ábacos Studio impresos en 3D: en un pipeline de captura con móvil, el modelo permite procesar cualquier configuración de columnas sin configuración manual previa.
- Control de calidad en fabricación aditiva: verificar automáticamente que una pieza impresa tiene el número de columnas esperado comparando la predicción con la especificación.
- Aplicaciones educativas de soroban: integrar la detección de columnas en herramientas de aprendizaje que necesiten adaptarse a distintos tamaños de ábaco.
- Procesamiento por lotes de renders o capturas: clasificar grandes volúmenes de imágenes de ábacos en el navegador o en Node.js con TF.js, sin infraestructura de GPU.
- Filtro de fiabilidad en producción: usar la política de rechazo (probabilidad ≥ 0,95 y picos coherentes) para derivar a revisión manual las imágenes dudosas, gracias a la ausencia de errores confiados en el conjunto de test.
- Prototipado de visión embebida: servir como ejemplo de red pequeña (11,8 MB) entrenada solo con datos sintéticos para aplicaciones de clasificación en dispositivo.

## Benchmarks y rendimiento

Resultados declarados por el autor en el model-index y la model card (no verificados de forma independiente):

| Metrica | Conjunto | Valor |
|---|---|---|
| Count right (confident) | Test retenido (seed 59003), vista completa, esquinas del frame finder | 98,6 % |
| Wrong and confident | Test retenido (seed 59003) | 0 % |

Desglose adicional de la model card en el conjunto de test retenido (211 imágenes):

| Esquinas | Acierto / error confiado / no seguro |
|---|---|
| Etiquetas exactas | 209 / 0 / 2 |
| Frame finder | 208 / 0 / 3 |
| Frame finder con marco bien encontrado (peor esquina ≤ 3 %) | 207 / 0 / 1 |

Error de posición de ranura (esquinas del finder): mediana 0,15 mm, p95 0,39 mm, p99 0,55 mm, máximo 0,80 mm. Por recuento, todos los valores dan 100 % salvo 4 columnas (30 aciertos, 1 no seguro), 9 columnas (33, 1) y 13 columnas (3, 1). Los recuentos 5–8 y 11–21 solo tienen 3–8 imágenes de test cada uno, por lo que su 100 % es evidencia débil. La ruta de navegador coincide con Python en 64/64 dibujos, con una diferencia máxima de probabilidad de 6,9 × 10⁻⁶.

## Requisitos de hardware

- Inferencia en CPU de navegador o móvil: el modelo pesa 11,8 MB en float32 y tiene 2,95 M de parámetros, por lo que cabe holgadamente en cualquier dispositivo moderno.
- No requiere GPU dedicada; puede ejecutarse con WebGL/WebGPU o WASM en el navegador mediante TF.js.
- Para reentrenamiento: se usó una RTX 2080 Ti (11 GB) durante 67 minutos; cualquier GPU consumer con ≥ 8 GB es suficiente.
- Despliegue: TensorFlow.js (`tf.loadGraphModel`), Keras 3 (backend PyTorch) para reentrenamiento o exportación. No se documentan opciones para vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. Los modelos de la misma familia del mismo autor (abacus-frame-finder y abacus-column-reader) son componentes complementarios de la misma cadena, no alternativas:

| Modelo | Función | Parametros | Licencia |
|---|---|---|---|
| abacus-column-counter (studio-c1) | Recuento de columnas y posiciones de ranura | 2,95 M | Apache 2.0 |
| abacus-frame-finder | Detección de las cuatro esquinas del marco | no disponible | no disponible |
| abacus-column-reader | Lectura de cada columna | no disponible | no disponible |

## Limitaciones y advertencias

- Entrenado solo con renders sintéticos de ábacos Studio; no se ha validado con fotografías reales de forma cuantitativa (el uso real se reporta solo cualitativamente).
- Los sorobanes tradicionales de 13 y 17 varillas del autor nunca se contaron correctamente: ese diseño queda fuera del alcance del modelo.
- Los recuentos 5–8 y 11–21 cuentan con muy pocas imágenes de test (3–8), por lo que su precisión del 100 % es evidencia débil.
- Requiere que las cuatro esquinas del marco estén visibles en la imagen; no está pensado para vistas parciales.
- Depende de la calidad del detector de marcos: aunque tolera errores de esquina, el rendimiento baja cuando el marco no se encuentra bien.
- La política de rechazo (umbral 0,95 y picos ≥ 0,5) es parte del contrato de uso; ignorarla puede degradar la fiabilidad.
- Licencia Apache 2.0: permite uso comercial, pero no se documentan garantías ni soporte.
- No se documentan sesgos demográficos ni de otro tipo; al operar sobre objetos impresos, el riesgo de sesgo social es bajo, pero el riesgo de alucinación se manifiesta como recuentos erróneos en configuraciones poco representadas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/thomashallock/abacus-column-counter
- Modelo previo de la cadena (frame finder): https://huggingface.co/thomashallock/abacus-frame-finder
- Modelo siguiente de la cadena (column reader): https://huggingface.co/thomashallock/abacus-column-reader
- Aplicación abaci.one: https://abaci.one
- Generador de ábacos Studio: https://abaci.one/create/abacus
- Repositorio de la aplicación (código de visión): https://github.com/antialias/abaci-one/tree/main/apps/web/src/lib/vision
