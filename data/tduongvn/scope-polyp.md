# tduongvn/scope-polyp

## Resumen

SCOPE y PVT-PraNet son dos checkpoints de segmentación de pólipos colorrectales en imágenes de colonoscopia, publicados por el autor tduongvn (HoangDuyVu) como material complementario de un informe académico de la asignatura CS412 (Computer Vision, 2026). Ambos modelos parten de la arquitectura PraNet (módulos RFB, decodificador parcial paralelo y tres etapas de atención inversa) sustituyendo su encoder Res2Net por un PVTv2-B2 preentrenado en ImageNet-1k. La única diferencia entre ambos es la cabeza gruesa que genera la primera predicción `c0`: una convolución lineal 1×1 en PVT-PraNet frente a una cabeza semántica residual (RSH) en SCOPE.

Cada modelo tiene aproximadamente 33,1 M de parámetros y devuelve cuatro mapas de logits `(c0, c1, c2, c3)`, siendo `c3` la predicción final. Se entrenaron sobre el pool de entrenamiento liberado con PraNet (Kvasir-SEG + CVC-ClinicDB, 1.305 imágenes de entrenamiento y 145 de validación interna) y se evalúan sobre cinco datasets públicos de pólipos.

El interés del release es fundamentalmente metodológico y docente: permite reproducir el protocolo de evaluación del informe y comparar dos variantes de cabeza de predicción sobre un mismo backbone. No es un modelo listo para producción clínica ni para uso comercial; su licencia es exclusivamente de investigación.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | PraNet (RFB, decodificador parcial paralelo, 3 etapas de atención inversa) con encoder PVTv2-B2 |
| Parámetros totales | ~33,1 M por modelo |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión; entradas de 352 y 448 px) |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no aplica (segmentación de imagen) |
| Licencia | research-only (académica, no comercial); `license: other` |
| Formato de pesos | safetensors (`pvt-pranet/model.safetensors`, `scope/model.safetensors`); encoder en `.pth` (`pretrained/pvt_v2_b2.pth`) |

## Arquitectura y entrenamiento

Ambos modelos son PraNet con encoder PVTv2-B2. Las características del PVTv2 en strides 8, 16 y 32 se proyectan a los anchos de canal de Res2Net mediante convoluciones 1×1 sin sesgo, de modo que el resto del decodificador PraNet (RFB, decodificador parcial paralelo y atención inversa) opera sin cambios. La salida son cuatro mapas de logits; la predicción final es `c3`. SCOPE introduce una cabeza semántica residual `c0 = q(H + φ([H, 0]))` con `H = Π(S)`, de 5.985 parámetros en entrenamiento y 4.609 tras plegar la rama constante para inferencia; PVT-PraNet mantiene la cabeza lineal de 97 parámetros.

El entrenamiento sigue la receta multiescala del código Polyp-PVT: batch 16, tamaños 256/352/448 con una actualización AdamW por tamaño (lr 1e-4, weight decay 1e-4), función de pérdida de estructura sobre las cuatro salidas, recorte de gradiente a ±0,5 y sin aumento de datos. Se conserva el checkpoint con mejor validación interna. PVT-PraNet se entrenó 94 épocas (Dice interno 0,9368) y SCOPE 47 épocas (Dice interno 0,9360). El protocolo de reproducibilidad está documentado en `docs/REPRODUCIBILITY.md` del repositorio de código.

## Capacidades

- Segmentación binaria de pólipos en imágenes de colonoscopia (máscara final a partir de `c3 >= 0`).
- Salida multiescala con cuatro mapas de logits (`c0` a `c3`) aprovechables para supervisión profunda o análisis intermedio.
- Inferencia a dos resoluciones (352 y 448 px) con promedio de logits, tal como se usa en la evaluación publicada.
- Entrada RGB con normalización ImageNet, tensor `(N, 3, H, W)`.
- No soporta tool calling, agentes, texto, audio ni capacidades multilingües: es un modelo puramente visual.
- No dispone de modo de razonamiento ni etiquetas think.

## Casos de uso

- Reproducción de experimentos académicos: comparar PVT-PraNet y SCOPE bajo el mismo protocolo de evaluación (Dice a 352/448 px, umbral 0,5) para estudiar el efecto de la cabeza semántica residual.
- Docencia en visión por computador: usar el paquete `scope_polyp` y el script `tools/evaluate.py` para ilustrar segmentación médica, pérdida de estructura y evaluación multiescala.
- Investigación en segmentación médica: servir de baseline PVTv2-B2 + PraNet para proponer nuevas cabezas o decodificadores.
- Análisis de generalización de dominio: evaluar la caída de rendimiento en CVC-ColonDB y ETIS-LaribPolypDB frente a los conjuntos vistos (Kvasir, CVC-ClinicDB).
- Prototipado de pipelines de preprocesado en investigación: generar máscaras candidatas sobre imágenes de los datasets públicos para tareas downstream experimentales.
- Estudio de eficiencia de parámetros: comparar el impacto de 97 frente a 4.609 parámetros en la cabeza sobre la métrica final.

## Benchmarks y rendimiento

Dice de primer plano (%), salida final, entradas 352 y 448 px con promedio de logits, umbral 0,5:

| Modelo | Kvasir | CVC-ClinicDB | CVC-300 | CVC-ColonDB | ETIS-LaribPolypDB | Media (352/448) | Media (352 solo) |
|---|---:|---:|---:|---:|---:|---:|---:|
| PVT-PraNet | 92,83 | 91,44 | 89,82 | 81,03 | 79,73 | 86,97 | 86,55 |
| SCOPE | 92,66 | 93,25 | 89,80 | 80,82 | 79,00 | 87,11 | 87,01 |

Validación interna: PVT-PraNet 0,9368 (época 94); SCOPE 0,9360 (época 47). No se han publicado otros benchmarks (mIoU, curvas PR, latencias) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con ~33,1 M de parámetros en fp32 los pesos ocupan aproximadamente 130 MB, por lo que la VRAM necesaria la determina sobre todo la resolución de entrada y el tamaño de batch.
- GPU recomendadas: no especificadas por el autor; cualquier GPU con soporte PyTorch y memoria suficiente para inferencia a 448 px debería ser viable.
- GPU de consumo: previsiblemente cabe en tarjetas consumer modernas (p. ej. RTX 3060 en adelante) por el tamaño reducido del modelo, aunque el autor no publica requisitos oficiales.
- Despliegue: PyTorch mediante el paquete `scope_polyp` (`from_pretrained("scope")` o `from_pretrained("pvt-pranet")`). No se documentan exportaciones a ONNX, TensorRT, vLLM ni llama.cpp (no aplicables a este tipo de modelo).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto/entrada | Media Dice (5 datasets) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SCOPE (este release) | ~33,1 M | 352/448 px | 87,11 | research-only | Hugging Face |
| PVT-PraNet (este release) | ~33,1 M | 352/448 px | 86,97 | research-only | Hugging Face |
| PraNet original (Res2Net) | no disponible en la información | no disponible | no disponible en la información | no disponible | código público (citado) |
| Polyp-PVT | no disponible en la información | no disponible | no disponible en la información | no disponible | código público (citado) |

No se dispone de cifras comparativas verificadas de PraNet ni Polyp-PVT en la información proporcionada; el autor solo cita sus recetas y código como base.

## Limitaciones y advertencias

- Uso exclusivamente académico y no comercial según la licencia `research-only`.
- No es un dispositivo médico ni ha sido validado clínicamente; no debe usarse en diagnóstico ni en apoyo a decisión clínica.
- Entrenado solo con 1.305 imágenes de dos datasets públicos (Kvasir-SEG, CVC-ClinicDB); el rendimiento cae de forma notable en dominios no vistos (CVC-ColonDB ~81, ETIS-LaribPolypDB ~79 frente a ~92 en Kvasir).
- Sin aumento de datos en el entrenamiento, lo que puede limitar la robustez a variaciones de iluminación, endoscopio o preparación intestinal.
- Riesgo de falsos negativos y de sobreajuste a las características de los datasets de entrenamiento.
- Los datos de entrenamiento y test no se redistribuyen y quedan sujetos a las condiciones de sus proveedores.
- Los pesos dependen de PVTv2 (Apache 2.0), PraNet y Polyp-PVT; es necesario citar esos trabajos.
- No hay información publicada sobre sesgos demográficos ni sobre subgrupos de pacientes.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tduongvn/scope-polyp
- Repositorio de código: https://github.com/HoangDuyVu/polyp-seg-cv2026
- Documentación de reproducibilidad: https://github.com/HoangDuyVu/polyp-seg-cv2026/blob/main/docs/REPRODUCIBILITY.md
- Referencia externa citada en la búsqueda (detección de pólipos con IA en colonoscopia, PMC/NIH): https://pmc.ncbi.nlm.nih.gov/
