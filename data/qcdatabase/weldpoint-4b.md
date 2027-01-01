# qcdatabase/WeldPoint-4B

## Resumen

WeldPoint-4B es un modelo de visión y lenguaje (VLM) de 4.000 millones de parámetros, desarrollado por el equipo de QCDatabase.AI y WeldPoint, especializado en la lectura de planos isométricos de tuberías (piping isometrics) para extraer de forma automática mapas de soldadura estructurados. Se obtiene mediante ajuste fino (fine-tuning) del modelo base Qwen/Qwen3.5-4B con licencia Apache 2.0, y su tarea concreta es localizar cada junta soldada con coordenadas (x, y), tipo de unión (BW, SW, OW, FW), clasificación taller o campo, diámetro nominal (NPS) y cédula o presión (SCH40, STD, 3000#, DR11, etc.).

El modelo resuelve un cuello de botella de trabajo administrativo en control de calidad industrial: la transcripción manual de soldaduras desde planos a registros (weld logs) y paquetes de entrega. Su relevancia reside en que es un modelo compacto, ejecutable en local en una sola GPU de consumo (aproximadamente 9 GB en BF16, o cuantizado en portátil con Q8_0 o Q4_K_M) sin costes de API en la nube, y con la salvedad de que se ha entrenado exclusivamente con 6.000 planos sintéticos generados internamente, sin planos reales de clientes.

La negociación de contexto, la ventana de 16.384 tokens sugerida en la configuración de servicio y el formato de salida JSON con un recuento BOM inicial (bom_tally) seguido de la lista de soldaduras ordenada de izquierda a derecha facilitan su integración en pipelines de ingeniería y verificación.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language model basado en transformer multimodal (fine-tune de Qwen/Qwen3.5-4B) |
| Parametros totales | 4B (según nombre y base Qwen3.5-4B; tamaño exacto no detallado) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | 16.384 tokens (según configuración de servicio: --max-model-len 16384) |
| Tipos de cuantizacion | BF16 nativo; Q8_0 y Q4_K_M citados en la model card |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (compatible con transformers y vLLM; repositorio fusionado) |

## Arquitectura y entrenamiento

WeldPoint-4B deriva de Qwen/Qwen3.5-4B, un vision-language model multimodal de 4B parámetros. El ajuste fino adapta el modelo para leer planos isométricos como imágenes y producir una salida JSON con coordenadas normalizadas a un lienzo de 1.000 unidades de ancho, tipos de unión y atributos de especificación. El pipeline de inferencia se ejecuta con vLLM y una API compatible con OpenAI, con el processor_config.json del repositorio preservado para mantener calibrada la resolución normalizada de imágenes.

El entrenamiento se realizó con 6.000 hojas isométricas de tuberías 100 % sintéticas, procedentes de 4.665 BOM procedurales únicas, cubriendo seis estilos CAD y de campo (ISOGEN, Refinery Turnaround, rejilla europea A2, Redline, rejilla isométrica a mano y Classic), BOM separados de taller y campo, diseños de BOM a izquierda y derecha, especificaciones de carbono, inoxidable y HDPE, soportes de tubería, flechas de flujo, líneas de continuación y degradaciones de escaneo L0–L3. No se usaron planos reales de clientes. No se menciona en la información disponible el uso de RLHF, DPO ni otro método de alineación, ni el número de tokens de entrenamiento.

Una característica operativa destacable es que el modelo se entrenó con el modo de razonamiento desactivado (etiquetas think deshabilitadas) y con el formato de prompt JSON BOM-first, además de una convención de coordenadas normalizadas por anchura (x de 0 a 1000; y escalada con el mismo factor de píxel).

## Capacidades

- Lectura de planos isométricos de tuberías (imagen a texto) y extracción de juntas soldadas.
- Clasificación de tipo de unión: BW (butt weld, incluidas fusiones a tope en HDPE DR11/DR17), SW (socket weld), OW (olet/branch connection WOL, SOL, TOL) y FW (fillet weld, p. ej., soportes o trunnions soldados).
- Clasificación taller frente a campo (shop_or_field).
- Extracción de NPS y cédula o rating (SCH40, STD, 3000#, DR11, etc.).
- Producción de recuento BOM (bom_tally) y lista de soldaduras en orden de izquierda a derecha en JSON.
- Localización de coordenadas (x, y) normalizadas para superposición directa en el plano.
- Manejo de distintos estilos de dibujo (ISOGEN, refinería, rejilla A2 europea, redline, a mano, clásico) y degradaciones de escaneo L0–L3.
- Capacidad de generar mapas de soldadura sobre casos con cero soldaduras (spools abulonados).
- No se documentan capacidades de tool calling, agentes, visión general fuera del dominio de planos, audio ni matemáticas.

## Casos de uso

- **Creación automática de registros de soldadura (weld logs):** el modelo extrae todas las juntas con tipo, NPS y rating desde el isométrico y devuelve un JSON listo para importar en bases de datos de soldadura o en QCDatabase.AI, eliminando la transcripción manual.
- **Estimación del recuento de soldaduras para presupuestos:** a partir del bom_tally y de la lista de welds, permite calcular alcance y coste de soldadura por spool antes de fabricación, con previsión de decenas o cientos de juntas por plano.
- **Control de calidad y seguimiento NDE:** los campos shop_or_field y tipo de unión alimentan la clasificación de juntas para inspección no destructiva y auditorías ASME B31.3.
- **Verificación de estado en obra (redlines y escaneos L3):** la tolerancia a degradaciones L0–L3 permite procesar planos impresos, escaneados o fotografiados en campo y detectar cambios respecto a la versión digital.
- **Superposición interactiva sobre el plano:** con las coordenadas normalizadas se puede pintar un overlay de pines sobre la imagen original para revisión humana, como demuestra el script infer_weldpoint.py con --out-overlay.
- **Integración en pipelines locales sin nube:** al ejecutarse con vLLM en una sola GPU y sin API externa, se puede desplegar en el entorno del contratista para procesar volúmenes de planos manteniendo los datos en el cliente.
- **BOM takeoff y paquetes de entrega (turnover):** la salida estructura las soldaduras por orden de lectura y BOM, lo que agiliza la generación de paquetes de entrega y listas de materiales para el cliente.

## Benchmarks y rendimiento

Los resultados provienen de WeldBench-OneShot (holdout ciego v1.0) con 60 isométricos sintéticos y 614 soldaduras ground truth, con latencia mediana de 10,22 s en ejecución local a 1600 px:

| Modelo | Metodo / Runtime | Exact Count | Placement F1 | Typed F1 | Full-Record F1 | Latencia mediana |
|---|---|---:|---:|---:|---:|---:|
| Qwen/Qwen3.5-4B (base, zero-shot) | OneShot / local | 0/60 | 0,42 % | 0,42 % | 0,42 % | — |
| qcdatabase/WeldPoint-4B | OneShot / local (1600 px) | 60/60 | 94,46 % | 93,81 % | 92,35 % | 10,22 s |

El modelo logra recuentos exactos en 60 de 60 planos ciegos (614/614 soldaduras, incluidas 6 de 6 con cero soldaduras) y comete solo 4 errores de tipo de unión y 9 errores de atributos en el total de 614 juntas. No se han publicado resultados de benchmarks generales (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada: aproximadamente 9 GB en BF16 para inferencia; cuantizado Q8_0 o Q4_K_M cabe en portátil, según la model card.
- GPU recomendadas: una sola GPU de consumo (la model card indica ejecución en una GPU de consumo o portátil); no se especifican modelos concretos como RTX 4090, A100 o H100.
- Cabe en GPU de consumo: sí, en una única GPU de consumo con aproximadamente 9 GB; en cuantización Q8_0/Q4_K_M, en portátil.
- Opciones de despliegue: vLLM con API compatible con OpenAI (ejemplo: vllm serve con --dtype bfloat16 --max-model-len 16384 y puerto 8004); compatible con transformers (library_name: transformers). No se mencionan llama.cpp, Ollama ni TGI.
- Latencia y throughput: latencia mediana de 10,22 s por plano en el benchmark WeldBench; no se publica throughput en tokens/s.
- Requisitos adicionales: Pillow para el script de inferencia y superposición.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en WeldBench | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| qcdatabase/WeldPoint-4B | 4B | 16.384 tokens | Exact Count 60/60; Placement F1 94,46 %; Full-Record F1 92,35 % | Apache 2.0 | Hugging Face (qcdatabase/WeldPoint-4B) |
| Qwen/Qwen3.5-4B (base, zero-shot) | 4B | No disponible | Exact Count 0/60; Placement F1 0,42 %; Full-Record F1 0,42 % | Apache 2.0 (base) | Hugging Face |
| Otros VLM especializados en isométricos de tuberías | No disponible | No disponible | No disponible | No disponible | No disponible |

La model card solo compara con el modelo base sin ajustar; no identifica otros modelos especializados en lectura de isométricos de tuberías con resultados publicados. Los modelos frontier en la nube se mencionan en el benchmark pero sin cifras en la información disponible.

## Limitaciones y advertencias

- Entrenado solo con planos sintéticos (6.000 hojas, L0–L3): no hay evidencia de rendimiento sobre planos reales de clientes, por lo que el dominio real podría degradar las métricas del holdout.
- Solo idioma inglés: las anotaciones en otros idiomas (castellano, francés, etc.) no están validadas.
- Salida JSON sensible al formato: requiere prompt BOM-first y razonamiento desactivado (etiquetas think deshabilitadas); las coordenadas siguen un contrato específico (escala normalizada de 1000 unidades por anchura) y una resolución preservada en processor_config.json.
- Riesgo de alucinación: como todo VLM generativo, puede emitir soldaduras inexistentes o atributos incorrectos; el benchmark registró 4 errores de tipo y 9 de atributos en 614 juntas ciegas, lo que exige validación humana en producción.
- Degradaciones de escaneo L0–L3 cubiertas, pero no se documenta robustez ante planos extremadamente deteriorados, rotación arbitraria o baja resolución.
- Licencia Apache 2.0: permite uso comercial interno, pero conviene revisar las condiciones de los modelos base y los términos de QCDatabase.AI/WeldPoint para la integración de la salida con sus plataformas.
- Repositorio creado el 2026-12-31 con 0 descargas y 0 likes: disponibilidad y soporte comunitario limitados.
- Los generadores sintéticos son internos y no se liberan; puede limitar la reproducibilidad de la evaluación.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/qcdatabase/WeldPoint-4B
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Sitio de QCDatabase.AI: https://qcdatabase.ai/
- WeldPoint: https://weldpoint.ai/
- Leaderboard WeldBench: https://weldpoint.ai/weldbench/
- Script de inferencia (en la model card): infer_weldpoint.py dentro del repositorio del modelo
