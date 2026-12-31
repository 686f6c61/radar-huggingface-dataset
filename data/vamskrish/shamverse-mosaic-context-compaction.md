# vamskrish/shamverse-mosaic-context-compaction

## Resumen

MOSAIC (Modality-Oriented, Safety-Anchored Incremental Context) es un prototipo de investigación de Vamshi Krishna Adam (ShamVerse) publicado en Hugging Face como `vamskrish/shamverse-mosaic-context-compaction`. No es un modelo de pesos: el repositorio contiene un informe técnico, fuentes LaTeX editables y código de benchmark reproducible para evaluar la selección de evidencia en el contexto de agentes multimodales.

El problema que aborda es la compactación de contexto en sistemas agente: separar el estado autoritativo (objetivos, permisos, consentimiento) de la evidencia evictable (texto, imagen, OCR, vídeo, voz, música) y del estado nativo de caché del modelo, de modo que la rehidratación use la fuente original y revalide la autorización. La propuesta se articula mediante referencias tipadas y contratos de adaptador para varios modelos (Axiom/Axiom 124M, Lucent, Timbre, Counterpoint, Synchro, Continuum, Aether Canvas/Aether Canvas 112M, Resonance, Kinesis), que son contratos de integración y no evaluaciones nativas implementadas.

Su relevancia actual es metodológica más que de rendimiento: el experimento en GPU gratuita (Tesla T4, notebook de Kaggle 386749238, 31,3 s, PyTorch 2.11.0+cu130) sobre 1.024 casos generados proceduralmente con 292 paquetes por caso y presupuestos de 48/96 paquetes muestra una reducción del 83,56% de unidades retenidas y un resultado negativo explícito: la heurística de cobertura no está lista para promoción y la política simple de relevancia más estado protegido es la línea base respaldada por la evidencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No es un modelo neuronal; es un prototipo de investigación de selección/compactación de contexto para agentes multimodales (arquitectura propuesta con referencias tipadas y contratos de adaptador) |
| Parametros totales | no disponible (el repositorio no contiene pesos entrenados) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | no disponible (el repositorio contiene LaTeX, PDF, JSON de resultados, notebook y código; tamano del repo 0.0 GB) |

## Arquitectura y entrenamiento

MOSAIC propone separar tres capas: estado autoritativo del agente (objetivos, permisos y consentimiento), evidencia multimodal evictable conectada mediante referencias tipadas (texto, imagen, OCR, vídeo, voz y música) y estado local del modelo (KV cache, estado de difusión, estado acústico/visual en streaming), que queda explícitamente fuera del alcance del selector medido. La rehidratación exige la fuente original exacta y revalidar la autorización. Los adaptadores específicos por modelo (Axiom/Axiom 124M, Lucent, Timbre, Counterpoint, Synchro, Continuum, Aether Canvas/Aether Canvas 112M, Resonance, Kinesis) se describen como contratos de integración, no como evaluaciones nativas implementadas.

No hay entrenamiento: el experimento usa datos sintéticos generados proceduralmente (1.024 casos, 292 paquetes por caso, presupuestos de 24/48/96 paquetes y cuatro selectores). Las seis etiquetas de modalidad emplean formas de payload entero sintéticas idénticas, no medios reales, y las pruebas miden retención de identificadores de paquete, no calidad de respuesta. El entrenamiento con RLHF/DPO, decodificación especulativa y mecanismos de atención lineal no están presentes ni documentados. En el código ejecutado, la ruta de selección genera tres roles objetivo por modalidad solicitada; cualquier comentario que mencione seis no refleja la implementación real.

## Capacidades

- Selección de paquetes de contexto bajo presupuestos fijos (24, 48 y 96 paquetes) con cuatro selectores comparados.
- Preservación de fijaciones autoritativas: cuatro pines autoritativos permanecen intactos en cada caso sin desbordamiento.
- Paridad numérica CPU/CUDA: 48 celdas agregadas de selección coinciden exactamente entre NumPy y CUDA.
- Recuerdo de consulta conocida: 100% para relevancia sola y para MOSAIC con presupuesto de 48 paquetes.
- Evaluación de consultas diferidas: MOSAIC retiene el 5,75% de la evidencia objetivo, frente al 6,12% de relevancia sola y el 12,91% de selección uniforme; ningún método retiene un paquete objetivo completo.
- Medición de latencia del selector: p50 de 4,521 ms con batch 1 y 4,540 ms con batch 256 para MOSAIC, frente a 0,324 ms y 0,322 ms para relevancia sola en Tesla T4 (sin incluir codificación, transferencia host-dispositivo, recuperación, inferencia del modelo ni renderizado).
- Integración declarada (no implementada) mediante referencias tipadas y contratos de adaptador para texto, imagen, OCR, vídeo, voz y música.
- No incluye generación de texto, razonamiento, código, matemáticas, tool calling, agentes multi-paso ni capacidades multilingües, al no haber modelo de pesos asociado.

## Casos de uso

- Investigación reproducible en compactación de contexto: ejecutar `python benchmark.py` (fixture de corrección en NumPy) y `python benchmark.py --gpu` (selector CUDA con verificación de paridad) para reproducir las cifras publicadas y verificar el recibo `mosaic-gpu-results.json` con su SHA-256.
- Diseño de políticas de evicción para agentes multimodales: usar la comparación entre relevancia sola, MOSAIC, uniforme y el resto de selectores para decidir qué política mantener como línea base antes de integrar un modelo real.
- Auditoría de seguridad y permisos en agentes: el diseño de estado autoritativo separado de la evidencia y la revalidación de autorización en la rehidratación sirven como referencia para arquitecturas que requieren retención de políticas adversarias.
- Evaluación de consultas diferidas: emplear los casos sintéticos para medir cuánta evidencia objetivo sobrevive cuando la consulta no se conoce en el momento de la compactación, un escenario habitual en agentes de larga duración.
- Planificación de experimentos end-to-end: los criterios del autor (corpus naturales con derechos auditados, fuentes y hablantes retenidos, CER de OCR, WER de voz, precisión de localización temporal, preservación de eventos musicales, presupuestos por tokens/bytes por modelo y latencia de codificación/recuperación) definen una batería de evaluación reutilizable.
- Base para contratos de adaptador por modelo: los contratos para Axiom, Lucent, Timbre, Counterpoint, Synchro, Continuum, Aether Canvas, Resonance y Kinesis pueden usarse como especificación de interfaz al integrar modelos multimodales con estado nativo de caché.
- Revisión académica y preprints: el repositorio incluye manuscrito LaTeX editable, informe técnico en PDF y diagrama en Graphviz, útil como plantilla de reproducibilidad para trabajos de evaluación de contexto.

## Benchmarks y rendimiento

Datos del experimento en GPU gratuita (Tesla T4, CUDA device 0, asignación T4 x2, PyTorch 2.11.0+cu130; notebook de Kaggle 386749238, 31,3 s; recibo `mosaic-gpu-results.json`, SHA-256 `ca74d91986aeaa133a4425bd0d90f548dfe13c1f359efbe9fa8a55c46d5b677c`):

| Metrica | MOSAIC | Relevancia sola | Uniforme |
|---|---|---|---|
| Recuerdo de consulta conocida (presupuesto 48) | 100% | 100% | no disponible |
| Evidencia objetivo retenida en consulta diferida | 5,75% | 6,12% | 12,91% |
| Latencia p50 del selector, batch 1 (T4) | 4,521 ms | 0,324 ms | no disponible |
| Latencia p50 del selector, batch 256 (T4) | 4,540 ms | 0,322 ms | no disponible |

| Metrica agregada | Valor |
|---|---|
| Casos sinteticos | 1.024 |
| Paquetes por caso | 292 |
| Presupuestos evaluados | 24, 48 y 96 paquetes |
| Selectores comparados | 4 |
| Celdas de paridad NumPy/CUDA | 48 (coincidencia exacta) |
| Pines autoritativos intactos | 4 en cada caso sin desbordamiento |
| Unidades retenidas | 48 de 292 (reduccion del 83,56%, no es ratio de compresion de tokens, bytes, media ni KV cache) |
| Paquete objetivo completo retenido en consulta diferida | Ningun metodo |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K ni equivalentes) en la informacion disponible.

## Requisitos de hardware

- Al no contener pesos, no hay requisitos de VRAM por cuantizacion; las estimaciones de inferencia no aplican.
- Experimento ejecutado en Tesla T4 (CUDA device 0, asignacion T4 x2) en una notebook de Kaggle con PyTorch 2.11.0+cu130; 31,3 segundos de ejecucion total.
- Alternativa CPU: el fixture de correccion se ejecuta con `python benchmark.py` en NumPy; la GPU es opcional y solo se usa con `--gpu`.
- No se recomiendan GPU concretas (A100, H100, RTX 4090) porque el selector no ejecuta inferencia de modelo. Las latencias medidas (p50 de 4,521 ms por lote en T4) excluyen codificación, transferencia host-dispositivo, recuperación, inferencia del modelo y renderizado.
- Opciones de despliegue: ejecución directa con Python y PyTorch/CUDA, o la notebook `MOSAIC-GPU-PRIVATE.ipynb` seleccionando un acelerador GPU antes de ejecutar. No hay soporte de vLLM, llama.cpp, Ollama ni TGI.
- Rendimiento y memoria CUDA de extremo a extremo: no disponibles; el autor advierte explícitamente de no generalizar el microbenchmark del selector a throughput de produccion.

## Comparativa con modelos similares

| Aspecto | MOSAIC (prototipo) | Relevancia sola | Seleccion uniforme |
|---|---|---|---|
| Tipo | Selector de contexto con estado autoritativo protegido | Heuristica de relevancia | Muestreo uniforme |
| Recuerdo con consulta conocida (48 paquetes) | 100% | 100% | no disponible |
| Evidencia objetivo retenida (consulta diferida) | 5,75% | 6,12% | 12,91% |
| Latencia p50 (T4, batch 1) | 4,521 ms | 0,324 ms | no disponible |
| Licencia | no disponible | no disponible | no disponible |
| Pesos publicados | No | No | No |
| Disponibilidad | Repositorio de codigo e informe | Implementado en el benchmark | Implementado en el benchmark |

No se han identificado modelos comparables externos de la misma categoria en la informacion disponible.

## Limitaciones y advertencias

- El repositorio no contiene pesos entrenados ni integracion de produccion: no es un modelo desplegable.
- Resultado negativo declarado por el autor: la heuristica de cobertura no esta lista para promocion; la politica de relevancia mas estado protegido es la linea base respaldada por la evidencia hasta que existan evaluaciones end-to-end reales.
- Los datos son 100% sinteticos y generados proceduralmente; las seis etiquetas de modalidad usan payloads enteros identicos, no medios reales. Las pruebas miden retencion de identificadores de paquete, no calidad de respuesta.
- La reduccion del 83,56% de unidades retenidas no es un ratio de compresion de tokens, bytes, media ni KV cache.
- Las cifras de consulta diferida son bajas para todos los metodos (5,75%-12,91%) y ninguno conserva un paquete objetivo completo.
- Los contratos de adaptador (Axiom, Lucent, Timbre, Counterpoint, Synchro, Continuum, Aether Canvas, Resonance, Kinesis) son integraciones declaradas, no evaluaciones nativas implementadas.
- El estado nativo del modelo (KV cache, difusion, streaming acustico/visual) queda fuera del alcance medido; el microbenchmark no debe extrapolarse a throughput de produccion.
- Las latencias no incluyen codificacion, transferencia, recuperacion, inferencia ni renderizado.
- El preprint en alphaXiv (26 de diciembre de 2026) no ha pasado revision por pares y no supone afiliacion ni envio oficial a conferencia.
- La licencia no esta disponible en la informacion proporcionada; debe consultarse con el autor antes de cualquier uso comercial.
- Sesgos conocidos y riesgo de alucinacion: no disponibles, al no existir modelo generativo en el repositorio.
- Descargas y likes registrados: 0 y 0; el repositorio se creo el 23 de diciembre de 2026 y se actualizo el 31 de diciembre de 2026.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/vamskrish/shamverse-mosaic-context-compaction
- Perfil del autor: https://huggingface.co/vamskrish
- ShamVerse research: https://www.shamverse.ai/research
- Preprint tecnico en alphaXiv: https://www.alphaxiv.org/abs/2612.mosaic-cross-modal-evidence-selection
- Archivos citados en el repositorio: `benchmark.py`, `MOSAIC-GPU-PRIVATE.ipynb`, `mosaic-gpu-results.json`, `SHA256SUMS`, `manuscript.tex`, `architecture.svg`, `architecture.pdf`, `architecture.dot`, `MOSAIC-TECHNICAL-REPORT.pdf`
