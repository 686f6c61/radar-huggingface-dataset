# tester2k2/OCRX1-SATRN-Small-VNLP-E50

## Resumen

OCRX1-SATRN-Small-VNLP-E50 es un modelo de reconocimiento óptico de caracteres (OCR) especializado en matrículas de vehículos vietnamitas, desarrollado por el usuario tester2k2 y publicado en Hugging Face. Se trata de una adaptación de la arquitectura SATRN-Small (Self-Attention Text Recognition Network) implementada en PyTorch nativo, entrenada desde inicialización aleatoria para convertir imágenes recortadas de matrículas en cadenas alfanuméricas planas en orden de lectura.

El modelo resuelve un problema acotado y bien definido: la lectura de matrículas de una o dos líneas a partir de recortes ya localizados, no la detección de la matrícula dentro de una escena. Con 11,7 millones de parámetros, es un modelo compacto orientado a despliegue ligero, entrenado sobre 29.204 imágenes de entrenamiento y 3.304 de validación del conjunto VNLP.

Su relevancia es limitada pero específica: cubre un nicho (OCR de matrículas vietnamitas) con métricas de validación muy altas (99,52 % de exactitud de cadena exacta), aunque con un rendimiento notablemente inferior en el conjunto de test reservado (97,87 %) y sin licencia declarada, lo que condiciona su uso en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SATRN-Small (transformer encoder-decoder con atención nativa en PyTorch y máscara de validez) |
| Parametros totales | 11.718.312 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de imagen a texto, sin ventana de contexto textual) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | vietnamita (vi) |
| Licencia | no disponible (la licencia Apache-2.0 de MMOCR citada no aplica a los pesos) |
| Formato de pesos | `model.pt`, diccionario de estado PyTorch solo de pesos (no es un AutoModel de Transformers) |

## Arquitectura y entrenamiento

El modelo emplea una adaptación de SATRN-Small, una arquitectura transformer encoder-decoder diseñada para reconocimiento de texto en imágenes. La implementación usa atención nativa de PyTorch e incorpora una máscara de validez para gestionar las secuencias de salida. El modelo se entrenó desde inicialización aleatoria con pérdida de entropía cruzada sobre tokens supervisados, optimizador AdamW y 60 épocas totales.

El conjunto de entrenamiento consta de 29.204 imágenes VNLP y 3.304 de validación. El checkpoint seleccionado corresponde a la época 50, elegido por exactitud de cadena exacta en validación, con la tasa de error de caracteres (CER) como criterio de desempate. No se menciona en la información disponible el uso de RLHF, DPO ni datos sintéticos.

## Capacidades

- Reconocimiento de caracteres en matrículas vietnamitas a partir de imágenes recortadas.
- Soporte de matrículas de una y dos líneas, devolviendo una cadena alfanumérica plana en orden de lectura.
- Salida de tipo image-to-text (pipeline `image-to-text`).
- No realiza detección de matrículas: requiere que la imagen de entrada ya esté recortada.
- No dispone de tool calling, razonamiento multi-paso, agentes ni capacidades multimodales más allá de la lectura de imagen.
- Capacidad multilingüe limitada al vietnamita.

## Casos de uso

- Lectura de matrículas en sistemas de control de acceso: el modelo toma el recorte de la matrícula generado por un detector previo y devuelve la cadena alfanumérica para compararla con una lista de vehículos autorizados, aprovechando su alta exactitud en validación.
- Pipelines de peaje o parking automatizado: integrado tras un detector de matrículas, permite extraer el identificador del vehículo en tiempo real con un modelo de solo 11,7 M de parámetros, apto para despliegue en dispositivos con recursos limitados.
- Anonimización o indexación de imágenes de tráfico: extracción de la matrícula para etiquetar o enmascarar registros en bases de datos de vigilancia.
- Verificación documental de vehículos: comprobación de que la matrícula leída en una fotografía coincide con la registrada en un expediente.
- Investigación en OCR de matrículas vietnamitas: punto de partida reproducible (checkpoint, `config.json` con hashes SHA-256 y script de inferencia) para experimentos sobre SATRN-Small.
- Prototipado de sistemas de logística y flotas: lectura de matrículas en recortes de cámaras para registrar entradas y salidas de vehículos en instalaciones.

## Benchmarks y rendimiento

| Evaluación | Exact string | Character error rate |
|---|---:|---:|
| VNLP validation (3.304) | 99,52 % | 0,0795 % |
| VNLP held-out test (750) | 97,87 % | 0,4253 % |

El conjunto de test reservado utiliza etiquetas de origen provisionales, no verificadas de forma independiente. No se han publicado comparativas con otros modelos en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 11,7 M de parámetros en precisión completa (FP32) el modelo ocupa aproximadamente 47 MB de pesos, por lo que la VRAM necesaria es mínima (del orden de cientos de MB incluyendo activaciones y el framework).
- GPU recomendadas: cualquier GPU consumer moderna es suficiente; no se requieren A100 ni H100.
- Cabe en GPU consumer: sí, en cualquier GPU con al menos unos cientos de MB de VRAM (por ejemplo, GTX 1060, RTX 3060, RTX 4090) e incluso en CPU.
- Opciones de despliegue: PyTorch 2.6+, Pillow y NumPy con el script `inference.py` incluido; no es compatible con AutoModel de Transformers, por lo que vLLM, TGI u Ollama no aplican directamente.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| OCRX1-SATRN-Small-VNLP-E50 | 11,7 M | no disponible | 97,87 % exact string en test reservado | no disponible | Hugging Face (repo de 0,0 GB) |
| SATRN-Small (MMOCR, referencia arquitectónica) | no disponible | no disponible | no disponible | Apache-2.0 (código upstream) | Repositorio MMOCR |
| Otros modelos OCR de matrículas vietnamitas | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos suficientes para una comparativa cuantitativa con alternativas concretas.

## Limitaciones y advertencias

- El modelo no detecta matrículas: solo reconoce caracteres sobre recortes ya localizados.
- La exactitud puede ser sustancialmente menor en imágenes de cámara borrosas, recortadas o degradadas, según advierte el propio autor.
- Las etiquetas del conjunto de test reservado son provisionales y no están verificadas de forma independiente, por lo que el 97,87 % de exactitud debe tomarse con cautela.
- No hay licencia declarada para los pesos; la licencia Apache-2.0 de MMOCR corresponde al código upstream y no constituye una declaración de licencia de los pesos. El uso comercial queda en un limbo legal.
- El repositorio tiene 0 descargas y 0 likes, y un tamaño de 0,0 GB, lo que sugiere que los pesos pueden no estar disponibles o el repositorio estar incompleto.
- El modelo no es compatible con la API AutoModel de Transformers, lo que limita su integración en ecosistemas estándar.
- Uso restringido al vietnamita; no se ha evaluado en otros idiomas.
- Riesgo de alucinación de caracteres en recortes ambiguos o de baja calidad, propio de los modelos OCR generativos.

## Enlaces

- Hugging Face: https://huggingface.co/tester2k2/OCRX1-SATRN-Small-VNLP-E50
- Referencia arquitectónica MMOCR SATRN-Small (commit 966296f26ac34cf0e96d40ab4a0a94c9a697909a): https://github.com/open-mmlab/mmocr
