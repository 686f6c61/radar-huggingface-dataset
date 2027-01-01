# XeWay/DeepSeek-V4.1-Flash-1214-AutoRound-Native-MXFP4

## Resumen

DeepSeek-V4.1-Flash-1214-AutoRound-Native-MXFP4 es un empaquetado nativo para XeWay del modelo DeepSeek-V4.1-Flash-1214, un transformer de tipo mixture-of-experts (MoE) con 748.000 millones de parámetros totales y 16.000 millones activos, desarrollado originalmente por DeepSeek y cuantizado por Intel con AutoRound. XeWay, el motor de inferencia local para GPU Intel Arc (Alchemist y Battlemage), redistribuye este empaquetado en su formato propio `xeway-native-plain-v1`, sin ficheros GGUF, orientado a ejecutar el modelo en una o varias tarjetas Arc con volcado de expertos a RAM y almacenamiento local.

El paquete ocupa 501,3 GB (466,9 GiB) y mantiene los 40 bloques MoE (384 expertos por capa, 6 activos por token más 1 compartido) en cuantización MXFP4 sin pérdida (4,25 bits por peso), con proyecciones densas y cabeza LM en Q8_0, embedding en BF16 y una tabla Engram de 768 millones de filas almacenada en MXFP8Rows y leída bajo demanda desde NVMe/SSD local.

Es relevante porque permite, por primera vez en el ecosistema XeWay, ejecutar un modelo de esta escala (hasta 1M de contexto) sobre hardware Intel Arc de consumo y profesional mediante decodificación con expertos en streaming, a cambio de tasas de generación muy bajas (0,37 tok/s medidos en configuración mínima).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con KV comprimido, lightning indexer y tablas Engram de n-gramas en streaming |
| Parametros totales | 748.000 millones (748B) |
| Parametros activos | 16.000 millones (16B): 6 expertos enrutados + 1 compartido por token |
| Longitud de contexto | Hasta 1.000.000 tokens (1M) |
| Tipos de cuantizacion | MXFP4 sin pérdida (BlockX8, 4,25 bpw) en expertos enrutados; Q8_0 en proyecciones densas y cabeza LM; BF16 en embedding y normas; MXFP8Rows (E8M0 + E4M3) en tabla Engram |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | XeWay Native (`xeway-native-plain-v1`): `experts.bin`, `tensors.bin`, `xeway_model.json`, `model.meta`; sin GGUF |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE de 40 bloques, cada uno con 384 expertos enrutados (120 roles de experto en total) y 6 expertos activos por token más un experto compartido. Incorpora KV cache comprimido con lightning indexer y dos tablas Engram de n-gramas en streaming (la tabla principal tiene 768.022.850 filas × 256 dimensiones, 202,8 GB en MXFP8Rows). El contexto máximo es de 1M de tokens.

El paquete parte de `intel-ai/DeepSeek-V4.1-Flash-1214-MXFP4-AutoRound` (revisión `e54d252f14cb0022f0b1bf67885e1fc403309cfa`), una cuantización AutoRound MXFP4/MXFP8 del modelo original `deepseek-ai/DeepSeek-V4.1-Flash-1214`. XeWay lo reempaqueta aplicando su playbook de cuantización para Intel Arc: los expertos enrutados se preservan en MXFP4 sin pérdida (no hay INT4 de doble cuantización), las proyecciones densas y la cabeza LM se empaquetan previamente como GGML Q8_0, y la tabla Engram se codifica en MXFP8Rows con escalas E8M0 y 32 códigos E4M3 por cada 32 valores. El tokenizador es nativo `joyai-llm` BPE con 129.280 entradas de vocabulario más un mapa comprimido de tokens Engram de 99.092 entradas. No se dispone de datos sobre el número de tokens de entrenamiento, composición del dataset ni si hubo RLHF/DPO.

## Capacidades

- Generación de texto con contexto de hasta 1M de tokens.
- Razonamiento y matemáticas (capacidades heredadas del modelo base; no hay benchmarks publicados en la información disponible).
- Generación y comprensión de código presumiblemente, aunque no se documenta explícitamente en la model card.
- Soporte de tool calling y function calling mediante la API compatible con OpenAI y Anthropic que expone el motor XeWay.
- Soporte de agentes y razonamiento multi-paso a través de la API del motor.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Capacidad especial: tablas Engram de n-gramas en streaming como mecanismo de memoria/contexto extendido.
- Esta revisión es solo de tronco de texto: visión y DSpark están ausentes (`vision: absent`, `dspark: absent`).

## Casos de uso

- Procesamiento de documentos muy extensos: el modelo admite hasta 1M de tokens de contexto, lo que permite analizar contratos, bases de código o informes completos sin fragmentación, usando KV comprimido para reducir el consumo de memoria.
- Asistentes conversacionales de largo alcance en entornos locales: integrado en XeWay con API compatible con OpenAI/Anthropic, se puede conectar a aplicaciones existentes sin cambiar el código cliente, manteniendo conversaciones multi-turno sobre hardware Intel Arc.
- Investigación sobre cuantización y motores de inferencia: es un artefacto de referencia para estudiar MXFP4 sin pérdida, MXFP8Rows y streaming de expertos en Arc; los hashes SHA-256 por fichero permiten reproducir experimentos.
- Pruebas de agentes con tool calling en local: la API del motor permite exponer el modelo a frameworks de agentes que usen la interfaz OpenAI, útil para validar flujos multi-paso antes de llevarlos a un clúster.
- Prototipado de búsqueda aumentada (RAG) con corpus enormes: la combinación de contexto de 1M y tablas Engram en streaming permite alimentar grandes volúmenes recuperados sin truncar.
- Evaluación de capacidad de cómputo en hardware Intel de gama profesional/consumo: sirve para dimensionar cuántas Arc Pro B70 o tarjetas Arc de menor VRAM (6-24 GB) se necesitan para ejecutar un MoE de 748B con expertos en NVMe.
- Reproducibilidad en entornos aislados (sin red): el pack se distribuye como ficheros locales verificables, apto para laboratorios con requisitos de auditoría.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks (MMLU, HumanEval, GSM8K ni otros) en la información disponible.

Los únicos datos de rendimiento publicados son las mediciones de humo del propio motor en 1× y 2× Intel Arc Pro B70 de 32 GB (XeWay 2.0.0, almacenamiento local):

| Configuracion | Medida | Valor |
|---|---|---|
| 1× y 2× Arc Pro B70 32 GB | Carga y generación greedy corta | PASS |
| 1× y 2× Arc Pro B70 32 GB | Throughput (expertos desde SSD) | 0,37 tok/s |
| 1× y 2× Arc Pro B70 32 GB | TTFT (prompt de 18 tokens) | 38–48 s |

La configuración con 3× Arc Pro B70, 4–8 tarjetas, VRAM menor (6–24 GB), Alchemist (Xe1) y benchmarks de throughput con calidad/tools emparejada queda pendiente de cualificación.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el pack completo ocupa 501,3 GB (466,9 GiB) en disco. Las proyecciones densas (9,1 GiB) y el KV residen en VRAM; los expertos enrutados (268,9 GiB) y la tabla Engram (188,8 GiB) se vuelcan sobre VRAM, RAM del host y NVMe/SSD local mediante `--mmap-experts` y streaming bajo demanda.
- GPU recomendadas: Intel Arc Pro B70 de 32 GB (configuración mínima validada: 1× o 2×); Intel Arc Alchemist (Xe1) y Battlemage pendientes de cualificación.
- Configuraciones en evaluación: 3× Arc Pro B70, 4–8 tarjetas, y tarjetas con 6–24 GB de VRAM.
- No cabe completo en una GPU de consumo convencional; requiere almacenamiento NVMe/SSD local rápido (nunca CIFS/SMB/NFS según la documentación del autor).
- Opciones de despliegue: motor XeWay 2.0.0 o superior (`BUILDINFO` `deepseek41`) en modo nativo; no se menciona compatibilidad con vLLM, llama.cpp, Ollama ni TGI en esta revisión.
- Latencia y throughput medidos: 0,37 tok/s y TTFT de 38–48 s con prompt de 18 tokens en 1×/2× B70 con mayoría de expertos en SSD. `max_par: 1` (revisión de tronco de texto sin paralelización).

## Comparativa con modelos similares

| Modelo | Parametros totales / activos | Contexto | Cuantizacion | Tamaño en disco | Licencia |
|---|---|---|---|---|---|
| XeWay DeepSeek-V4.1-Flash-1214 Native MXFP4 | 748B / 16B | 1M | MXFP4 sin pérdida (4,25 bpw) + Q8_0 densas + MXFP8Rows Engram | 501,3 GB (466,9 GiB) | MIT |
| XeWay DeepSeek-V4.1-Flash-1214 Native INT3 | 748B / 16B | 1M | Mixta (3,425 bpw): 21 roles MXFP4 + 99 roles AutoRound3 | 445,3 GB (414,7 GiB) | MIT |
| XeWay DeepSeek-V4.1-Flash-1214 Native INT2 | 748B / 16B | 1M | Mixta (2,425 bpw): 21 roles AutoRound3 + 99 roles AutoRound2 | 377,3 GB (351,4 GiB) | MIT |
| `intel-ai/DeepSeek-V4.1-Flash-1214-MXFP4-AutoRound` | 748B / 16B | 1M | MXFP4 AutoRound (base de este repack) | No disponible | MIT |
| `deepseek-ai/DeepSeek-V4.1-Flash-1214` | 748B / 16B | 1M | BF16 original | No disponible | MIT |

La ventaja del pack MXFP4 frente a INT3 e INT2 es la preservación sin pérdida de las 40 capas de expertos; el coste es un 12,6 % más de disco respecto a INT3 y un 32,9 % más respecto a INT2. No hay modelos comparables de otros fabricantes con datos en la información disponible.

## Limitaciones y advertencias

- Esta revisión solo incluye el tronco de texto: sin visión ni DSpark (`vision: absent`, `dspark: absent`).
- `max_par: 1`: sin paralelización de inferencia; no apta para servir concurrencia.
- Rendimiento medido muy bajo: 0,37 tok/s y TTFT de 38–48 s en el único escenario cualificado (1×/2× Arc Pro B70). El tiempo de carga del pack de 501 GB desde SSD es considerable.
- Requiere XeWay 2.0.0 o superior con `BUILDINFO` `deepseek41`; no hay soporte documentado para vLLM, llama.cpp ni Ollama.
- La documentación indica explícitamente que los benchmarks y cualificaciones deben leer el pack desde NVMe/SSD local y nunca desde CIFS/SMB/NFS.
- El modelo base se publica bajo MIT; este repack también, por lo que no hay restricciones de licencia para uso comercial, pero el uso en producción debe verificar el cumplimiento de la licencia MIT original.
- Riesgo de alucinación y sesgos conocidos: no se documentan en la información disponible; deben asumirse los propios de un modelo de lenguaje de este tamaño.
- Idiomas soportados no documentados; conviene validar el comportamiento en castellano antes de desplegar.
- Solo una descarga y un "like" en el momento de la consulta; el paquete es muy reciente (creado 2026-12-28) y la mayoría de configuraciones de hardware están pendientes de cualificación.
- Los ficheros son grandes y autocontenidos; la integridad debe comprobarse con los SHA-256 publicados en `xeway_model.json`.

## Enlaces

- Pack en Hugging Face: https://huggingface.co/XeWay/DeepSeek-V4.1-Flash-1214-AutoRound-Native-MXFP4
- Variante INT3: https://huggingface.co/XeWay/DeepSeek-V4.1-Flash-1214-AutoRound-Native-INT3
- Variante INT2: https://huggingface.co/XeWay/DeepSeek-V4.1-Flash-1214-AutoRound-Native-INT2
- Cuantización base de Intel: https://huggingface.co/intel-ai/DeepSeek-V4.1-Flash-1214-MXFP4-AutoRound
- Modelo original: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- Licencia original: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214/blob/main/LICENSE
- Repositorio XeWay: https://github.com/WelcomeToTheWeb/XeWay
- Playbook de cuantización Intel Arc: https://github.com/WelcomeToTheWeb/XeWay/blob/main/docs/INTEL_QUANTIZATION_PLAYBOOK.md
- Revisión del modelo base usada: `e54d252f14cb0022f0b1bf67885e1fc403309cfa` (intel-ai/DeepSeek-V4.1-Flash-1214-MXFP4-AutoRound)
