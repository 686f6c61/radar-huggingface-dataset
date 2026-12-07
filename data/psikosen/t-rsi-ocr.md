# psikosen/t-rsi-ocr

## Resumen

T-RSI Fast Reflex OCR es un modelo de reconocimiento óptico de caracteres (OCR) de líneas de texto desarrollado por el usuario psikosen. Se trata de un modelo experimental de tipo BitNet ternario, donde cada peso toma únicamente los valores -1, 0 o +1 (1.58 bits por peso), empaquetados cuatro por byte. Con solo 1.284.928 parámetros totales, el modelo ocupa aproximadamente 494 KB y está pensado para inferencia en el borde (edge AI) con un motor en C sin dependencias.

El modelo resuelve la transcripción de tiras de imagen de 32 píxeles de alto a secuencias de caracteres mediante CTC, decodificado con búsqueda de haz de prefijos sobre un modelo de lenguaje de caracteres de 27 KB. Su relevancia radica en que, según las mediciones del autor, iguala o supera a Tesseract 5 en precisión de caracteres en todos los escenarios evaluados, con una latencia 8 veces menor y 5.6 veces menos memoria en hardware ARM con instrucciones SIMD.

La versión actual del motor (v4) es una release de decodificación e implementación: los pesos no cambian, pero se introduce la fusión multi-stretch como método por defecto, que reduce la brecha de coincidencia exacta de línea frente a Tesseract. Todos los resultados son declarados por el autor y no han sido replicados de forma independiente.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BitNet ternario (pesos -1, 0, +1) con CTC para reconocimiento de líneas de texto |
| Parametros totales | 1.284.928 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (entrada: tira de imagen de 32 píxeles de alto) |
| Tipos de cuantizacion | 1.58-bit ternario nativo (pesos empaquetados 4 por byte); tag 8-bit en Hugging Face |
| Idiomas soportados | Inglés (en) |
| Licencia | MIT |
| Formato de pesos | safetensors (transformers); motor C propio |

## Arquitectura y entrenamiento

El modelo es un reconocedor de líneas de texto basado en una red neuronal con pesos ternarios (BitNet), donde cada peso se restringe a -1, 0 o +1 y se empaqueta a razón de cuatro pesos por byte, lo que da lugar a un artefacto de aproximadamente 494 KB. La entrada es una tira de imagen de 32 píxeles de altura y la salida se produce mediante Connectionist Temporal Classification (CTC), decodificada con búsqueda de haz de prefijos apoyada en un modelo de lenguaje de caracteres de 27 KB.

El entrenamiento se realizó sobre datos sintéticos multi-fuente y líneas extraídas de documentos PDF, con separación por archivo y deduplicación por huella de contenido entre entrenamiento y test. No se detalla en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset ni si se aplicaron técnicas de RLHF o DPO. La innovación técnica destacable es la fusión multi-stretch: se decodifica la misma línea con varias escalas horizontales, se alinean las tramas mediante DTW, se promedian las log-probabilidades y se decodifica una sola vez, lo que supera al voto sobre cadenas decodificadas (ROVER) en 1.8 puntos de coincidencia exacta de línea.

## Capacidades

- Reconocimiento de líneas de texto a partir de imágenes de 32 píxeles de alto, con salida de caracteres mediante CTC.
- Decodificación con búsqueda de haz de prefijos sobre un modelo de lenguaje de caracteres de 27 KB.
- Fusión multi-stretch configurable (`single`, `auto`, `pair`, `autofull`, `full`) para mejorar la coincidencia exacta de línea.
- Motor de inferencia en C sin dependencias, con soporte de SIMD NEON y la instrucción dot-product de ARMv8.2.
- Soporte de multihilo para aumentar el throughput (4.8 veces según el autor).
- Capacidad multilingüe limitada al inglés.
- No dispone de tool calling, function calling, razonamiento multi-paso ni modo thinking.
- No dispone de capacidades de visión general, audio ni generación de texto libre: es un OCR especializado.

## Casos de uso

- Digitalización de documentos escaneados en inglés: el modelo transcribe líneas de PDF rasterizadas con una tasa de error de caracteres del 2.28% en documentos reales, adecuado para pipelines de extracción de texto en servidores de bajos recursos.
- OCR en dispositivos de borde: con 494 KB de pesos y un motor C sin dependencias, puede desplegarse en microcontroladores o dispositivos ARM sin GPU para lectura de etiquetas y formularios.
- Procesamiento por lotes de alto rendimiento: en un Apple M4 Max alcanza 7.5 ms por línea en modo `single` y 14.2 ms en modo `pair`, lo que permite procesar grandes volúmenes de líneas en paralelo con multihilo.
- Extracción de texto de facturas y recibos en inglés: la ventana de entrada de 32 píxeles de alto y la decodificación CTC permiten integrarlo en flujos de captura documental con requisitos de memoria mínimos.
- Preprocesado para sistemas de búsqueda documental: la baja latencia y el reducido consumo de memoria lo hacen apto para indexar texto de archivos PDF a gran escala antes de pasarlo a un motor de búsqueda.
- Validación de calidad en digitalización masiva: al comparar su salida con la capa de texto de PDFs digitales, puede usarse como verificador barato de pipelines OCR existentes.
- Investigación en cuantización extrema: sirve como banco de pruebas reproducible para estudiar el impacto de pesos ternarios en tareas de reconocimiento visual de texto.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados de forma independiente):

| Escenario | Métrica | T-RSI | Tesseract 5 |
|---|---|---|---|
| Fuentes sintéticas, limpias | CER | 0.0050 | 0.0191 |
| Fuentes sintéticas, limpias | WER | 0.0203 | No disponible |
| Fuentes sintéticas, limpias | Coincidencia exacta | 0.937 | 0.757 |
| Fuentes sintéticas, degradadas | Coincidencia exacta | 0.923 | 0.703 |
| Documentos reales (3000 líneas) | CER | 0.0228 | No disponible |
| Documentos reales (3000 líneas) | WER | 0.0658 | No disponible |
| Documentos reales (3000 líneas) | Coincidencia exacta | 0.789 | No disponible |
| Documentos limpios (corpus ampliado) | Precisión de caracteres | 97.72% | 97.62% |
| Documentos limpios | Coincidencia exacta | 84.3% | 87.9% |

Rendimiento del motor C en 2.000 líneas retenidas sobre M4 Max:

| Decodificación | Precisión de caracteres | WER | Coincidencia exacta | ms/línea |
|---|---|---|---|---|
| `--fuse=single` | 97.16% | 0.0841 | 71.70% | 7.5 |
| `--fuse=auto` | 97.39% | 0.0742 | 76.50% | 11.9 |
| `--fuse=pair` (por defecto) | 97.39% | 0.0739 | 76.25% | 14.2 |
| `--fuse=autofull` | 97.53% | 0.0708 | 79.00% | 23.3 |
| `--fuse=full` | 97.53% | 0.0710 | 79.00% | 33.3 |
| 4 cadenas + voto ROVER | 97.46% | 0.0733 | 78.05% | No disponible |
| Tesseract 5 | 97.51% | 0.0503 | 84.60% | ~106 |

## Requisitos de hardware

- VRAM estimada: inferior a 1 MB para los pesos (494 KB), más overhead mínimo del motor; cabe en cualquier GPU consumer e incluso en CPU.
- GPU recomendadas: no requiere GPU; el motor C está optimizado para ARM con NEON y dot-product de ARMv8.2 (medido en Apple M4 Max). En x86 sin SIMD equivalente la latencia sube a 144 ms por línea, similar a Tesseract.
- Cabe en GPU consumer: sí, en cualquiera, aunque el diseño está orientado a CPU y dispositivos de borde.
- Opciones de despliegue: transformers (pesos safetensors), motor C propio del proyecto, y potencialmente llama.cpp u Ollama si se adapta el formato, aunque no se documenta soporte oficial.
- Latencia y throughput: 7.5 ms por línea en modo `single` y 14.2 ms en modo `pair` sobre M4 Max; 144 ms por línea sin SIMD. El autor reporta 3.9 veces más velocidad por línea y 4.8 veces más throughput con hilos en la versión v4 del motor.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Precisión de caracteres (docs limpios) | Coincidencia exacta | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| T-RSI OCR | 1.284.928 | Línea de 32 px de alto | 97.72% | 84.3% | MIT | Hugging Face |
| Tesseract 5 | No disponible | No aplica (OCR clásico) | 97.62% | 87.9% | Apache 2.0 | Código abierto |
| TrOCR (no incluido en la información) | No disponible | No disponible | No disponible | No disponible | No disponible | No disponible |

La comparación directa disponible en la información se limita a Tesseract 5. No se dispone de datos de otros modelos OCR comparables en la documentación proporcionada.

## Limitaciones y advertencias

- Todos los resultados son declarados por el autor y no han sido replicados de forma independiente; deben tratarse como reproducibles por el usuario, no como verificados.
- La ventaja de velocidad es específica de ARM: sin SIMD la latencia cae a 144 ms por línea, equivalente a Tesseract.
- La coincidencia exacta de línea es inferior a Tesseract en documentos limpios (84.3% frente a 87.9%), debido a la naturaleza de CTC, que trata cada paso temporal de forma condicionalmente independiente y no detecta palabras mal formadas.
- Solo soporta inglés; no hay capacidades multilingües documentadas.
- Es una release experimental de investigación, no un producto listo para producción sin validación adicional.
- Riesgo de alucinación y errores de sustitución de caracteres en líneas difíciles, aunque el modelo no genera texto libre.
- La licencia MIT permite uso comercial, pero el carácter experimental y la falta de verificación independiente desaconsejan su uso en producción crítica sin pruebas propias.
- No dispone de tool calling, agentes ni razonamiento multi-paso.

## Enlaces

- Hugging Face: https://huggingface.co/psikosen/t-rsi-ocr
- Paper BitNet (referencia arXiv:2410.16144): https://arxiv.org/abs/2410.16144
- Paper CTC (referencia arXiv:2002.01276): https://arxiv.org/abs/2002.01276
