# tduongvn/scope-polyp

## Resumen

SCOPE y PVT-PraNet son dos checkpoints de segmentación de pólipos en imágenes de colonoscopia desarrollados por Tung-Duong Le-Duc, Thanh-Nhan Nguyen y Duy-Vu Hoang (University of Science, VNU-HCM), publicados junto al artículo "What Closes the Gap from PraNet to Polyp-PVT? A Controlled Study of Coarse-to-Fine Polyp Segmentation" (arXiv:2612.19805). Ambos modelos parten de la arquitectura PraNet (módulos RFB, decodificador parcial paralelo y tres etapas de reverse attention) con un encoder PVTv2-B2 preentrenado en ImageNet-1k, y difieren únicamente en la cabeza semántica gruesa que genera la primera predicción `c0`.

El modelo SCOPE sustituye la cabeza lineal 1×1 de PraNet por una cabeza semántica residual (RSH) de 5.985 parámetros en su forma publicada, mientras que PVT-PraNet conserva la cabeza lineal original de 97 parámetros. Cada modelo tiene aproximadamente 33,1 M de parámetros y devuelve cuatro mapas de logits `(c0, c1, c2, c3)`, siendo `c3` la predicción final. El interés de la publicación radica en que aísla experimentalmente qué componente explica la mejora de Polyp-PVT frente a PraNet, ofreciendo una comparación controlada con receta de entrenamiento reproducible.

La relevancia es fundamentalmente académica: se trata de un estudio de ablación reproducible sobre segmentación médica con licencia exclusivamente de investigación, no de un modelo listo para producción clínica.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | PraNet (RFB, decodificador parcial paralelo, reverse attention) con encoder PVTv2-B2 |
| Parametros totales | ~33,1 M (33,14 M PVT-PraNet / 33,15 M SCOPE en forma de entrenamiento; los ficheros liberados omiten tensores inactivos) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo de visión, no de lenguaje) |
| Tipos de cuantizacion | No disponible (pesos en safetensors de precisión completa) |
| Idiomas soportados | No disponible (modelo de imagen) |
| Licencia | Research-only (académica, no comercial) |
| Formato de pesos | safetensors (`pvt-pranet/model.safetensors`, `scope/model.safetensors`); encoder en `.pth` (`pretrained/pvt_v2_b2.pth`) |

## Arquitectura y entrenamiento

Ambos modelos comparten el backbone PraNet con encoder PVTv2-B2. Las características de PVTv2 a strides 8, 16 y 32 se proyectan a los anchos de canal de Res2Net mediante convoluciones 1×1 sin sesgo. La única diferencia arquitectónica está en la cabeza gruesa que mapea la característica semántica de 96 canales a `c0`: PVT-PraNet usa una convolución lineal 1×1 (97 parámetros) y SCOPE emplea una cabeza residual semántica `c0 = q(H + φ([H, 0]))`, `H = Π(S)`, con 14.497 parámetros en forma de entrenamiento, 5.985 en la forma liberada y 4.609 tras plegar la rama constante para inferencia.

El entrenamiento se realizó sobre el pool de PraNet (Kvasir-SEG + CVC-ClinicDB), dividido a nivel de imagen en 1.305 imágenes de entrenamiento y 145 de validación interna. Se aplicó la receta multi-escala de Polyp-PVT: batch 16 sin acumulación de gradientes, tamaños 256/352/448 con una actualización AdamW por tamaño (lr 1e-4, weight decay 1e-4), structure loss sobre las cuatro salidas, clamp de gradientes ±0,5, sin aumentación de datos y 100 épocas. Se conservó el checkpoint con mejor validación interna (época 94 para PVT-PraNet, 47 para SCOPE). La ejecución de SCOPE difirió del protocolo del artículo en semilla, TF32 y número de épocas (99).

## Capacidades

- Segmentación binaria de pólipos en imágenes de colonoscopia, con predicción a partir de `c3 >= 0`.
- Salida de cuatro mapas de logits `(c0, c1, c2, c3)` que permiten supervisión multi-escala y análisis intermedio.
- Inferencia multi-escala: los resultados publicados promedian los logits de entradas de 352 y 448 px.
- Procesamiento de imágenes normalizadas con estadísticas de ImageNet.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües.
- No dispone de modo thinking ni de capacidades de visión general más allá de la segmentación.

## Casos de uso

- Investigación en segmentación médica: reproducción de los experimentos del artículo y comparación controlada entre cabezas lineales y residuales sobre Kvasir-SEG y CVC-ClinicDB.
- Docencia en visión por computador médica: uso como ejemplo didáctico de PraNet con encoder PVTv2 y de diseño de ablaciones reproducibles.
- Benchmarking de métodos de segmentación de pólipos: evaluación con el protocolo del repositorio `scope_polyp` sobre los cinco conjuntos del artículo (Kvasir, CVC-ClinicDB, CVC-300, CVC-ColonDB, ETIS-LaribPolypDB).
- Desarrollo de pipelines de evaluación: integración en scripts de validación con métrica Dice a umbral 0,5 para comparar checkpoints propios frente a los publicados.
- Estudio de transferencia de dominio: análisis del rendimiento en conjuntos no vistos (CVC-ColonDB, ETIS-LaribPolypDB) frente a los vistos, útil para investigar generalización en imagen médica.
- Punto de partida para fine-tuning académico: inicialización con los pesos liberados o con el encoder PVTv2-B2 para experimentos sobre otros datasets de pólipos.

## Benchmarks y rendimiento

Dice de primer plano (%), salida final, entradas 352 y 448 px con logits promediados, umbral 0,5, media por imagen. Tabla I del artículo.

| Modelo | Kvasir | CVC-ClinicDB | CVC-300 | CVC-ColonDB | ETIS-LaribPolypDB | Media (352/448) | Media (352 solo) |
|---|---:|---:|---:|---:|---:|---:|---:|
| PVT-PraNet | 92,83 | 91,44 | 89,82 | 81,03 | 79,73 | 86,97 | 86,55 |
| SCOPE | 92,66 | 93,25 | 89,80 | 80,82 | 79,00 | 87,11 | 87,01 |

Validación interna: 0,9368 (PVT-PraNet, época 94) y 0,9360 (SCOPE, época 47).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con ~33 M de parámetros en precisión completa, la huella de pesos ronda los 130 MB, más activaciones dependientes de la resolución de entrada (352 o 448 px).
- GPU recomendadas: no especificadas por los autores. Cualquier GPU con al menos 2-4 GB de VRAM debería poder ejecutar la inferencia a las resoluciones indicadas.
- Compatibilidad con GPU de consumo: previsiblemente sí en tarjetas consumer modernas (por ejemplo, RTX 3060 o superiores), aunque no hay datos publicados que lo confirmen.
- Opciones de despliegue: paquete Python `scope_polyp` del repositorio `HoangDuyVu/polyp-seg-cv2026` con `from_pretrained("scope")` o `from_pretrained("pvt-pranet")`; script `tools/evaluate.py`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo de segmentación).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Rendimiento (Dice medio) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SCOPE (este repo) | ~33,1 M | Imagen 352/448 px | 87,11 | Research-only | Hugging Face + GitHub |
| PVT-PraNet (este repo) | ~33,1 M | Imagen 352/448 px | 86,97 | Research-only | Hugging Face + GitHub |
| Polyp-PVT (referencia del artículo) | No disponible en la información | No disponible | No disponible en la información | No disponible | Código público citado en el artículo |

## Limitaciones y advertencias

- Licencia research-only: prohibido el uso comercial; los pesos son solo para investigación académica y docencia.
- No son dispositivos médicos ni han sido validados para uso clínico.
- Entrenados sobre solo 1.305 imágenes de dos datasets públicos; el rendimiento cae de forma notable en dominios no vistos (CVC-ColonDB ~81, ETIS-LaribPolypDB ~79 frente a ~92-93 en Kvasir/CVC-ClinicDB).
- Los datos de entrenamiento y test no se redistribuyen y quedan sujetos a los términos de sus proveedores.
- Los pesos dependen de PVTv2 (Apache 2.0), PraNet y Polyp-PVT; es obligatorio citar estos trabajos.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; no hay evidencia comunitaria de uso en producción.
- No hay información sobre sesgos, calibración ni comportamiento en poblaciones o dispositivos de captura distintos a los de los datasets de entrenamiento.

## Enlaces

- Hugging Face: https://huggingface.co/tduongvn/scope-polyp
- Artículo: https://arxiv.org/abs/2612.19805
- Página del proyecto: https://hoangduyvu.github.io/polyp-seg-cv2026
- Vídeo demo: https://www.youtube.com/watch?v=9UL7eeDJsC0
- Código y configuraciones: https://github.com/HoangDuyVu/polyp-seg-cv2026
- Notas de reproducibilidad: https://github.com/HoangDuyVu/polyp-seg-cv2026/blob/main/docs/REPRODUCIBILITY.md
