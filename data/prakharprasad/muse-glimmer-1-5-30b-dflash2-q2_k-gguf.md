# prakharprasad/Muse-Glimmer-1.5-30B-DFlash2-Q2_K-GGUF

## Resumen

Muse-Glimmer-1.5-30B-DFlash2-Q2_K es una cuantización mixta de 2 bits del borrador (*drafter*) DFlash-2 asociado al modelo Muse-Glimmer-1.5-30B, publicada por el usuario prakharprasad sobre el repositorio base de Unsloth. No es un modelo generativo completo, sino un modelo auxiliar de decodificación especulativa que propone tokens candidatos para que el modelo objetivo (Muse-Glimmer-1.5-30B en formato GGUF) los verifique, acelerando la inferencia sin pérdida matemática de calidad.

El interés de esta variante concreta es de optimización de memoria: mantiene en BF16 los 13 tensores de proyección de selectores y convolución, cuantiza `fc.weight` a Q4_K y comprime el resto a Q2_K, lo que reduce el peso del borrador a 1.360,12 MiB (1.347,64 MiB de tensores, 4,08 BPW) frente a los 1.784,23 MiB del borrador oficial Q4_K_M. Según el autor, ese ahorro de 436,6 MiB permite ampliar la caché KV del modelo objetivo en una única RTX 4090 de 24 GB desde 864K hasta 928K tokens (950.272) con cuantización Q8_0/Q8_0 y sin descarga a CPU.

El modelo base es Muse-Glimmer-1.5-30B, atribuido en los agradecimientos a Meta Superintelligence Labs, con formato GGUF y arquitectura de decodificación especulativa DFlash-2 (Inco AI y Z-Lab). La licencia declarada es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Borrador de decodificación especulativa DFlash-2 sobre transformer; cuantización mixta GGUF |
| Parametros totales | 2.772.159.744 (metadatos del Hub para este repo) |
| Parametros activos | No disponible |
| Longitud de contexto | No aplica al borrador; el contexto lo fija el modelo objetivo (probado hasta 950.272 tokens con caché KV) |
| Tipos de cuantizacion | Q2_K mixto: Q2_K en FFN/atención, Q3_K/Q4_K por defecto de `llama-quantize`, `fc.weight` en Q4_K, 13 tensores de selector/convolución en BF16 (4,08 BPW) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp), 1.360,12 MiB totales / 1.347,64 MiB de tensores |

## Arquitectura y entrenamiento

El artefacto es un borrador de decodificación especulativa DFlash-2, no un modelo entrenado desde cero. La decodificación especulativa con muestreo por rechazo es matemáticamente sin pérdida: el borrador propone hasta 7 tokens candidatos (`--spec-draft-n-max 7`) y el modelo objetivo Muse-Glimmer-1.5-30B verifica cada uno, de modo que la salida final coincide con la del objetivo.

La cuantización se realizó en una sola pasada desde `dflash-Muse-Glimmer-1.5-30B-BF16.gguf` (derivado de `unsloth/Muse-Glimmer-1.5-30B-GGUF`) con `llama-quantize Q2_K` y reglas `--tensor-type` específicas: `fc.weight=q4_K` y BF16 para `selector_hidden.weight`, `selector_predecessor.weight`, `selector_successor.weight`, `attn_conv_proj.weight` y `ffn_conv_proj.weight`. No se proporcionan datos de entrenamiento, número de tokens, composición del dataset ni si hubo RLHF o DPO, porque el autor no entrena el modelo, solo lo cuantiza.

## Capacidades

- Generación de borradores de tokens para decodificación especulativa con el modelo objetivo Muse-Glimmer-1.5-30B en llama.cpp (`--spec-type draft-dflash2`).
- Verificación sin pérdida: al ser un borrador, no altera la distribución de salida del modelo objetivo.
- Soporte de contextos muy largos en el objetivo: probado con 128K, 256K y 512K tokens, y con arranque hasta 950.272 tokens (928K) en una RTX 4090.
- Compatibilidad con `llama-server` y la API de endpoints compatible de Hugging Face (`endpoints_compatible`).
- Compatibilidad con modo de razonamiento del objetivo (`--reasoning-effort xhigh` en el quickstart) y plantilla Jinja (`--jinja`).
- No dispone de capacidades propias de visión, audio, tool calling ni agentes: esas funciones residen en el modelo objetivo, no en el borrador.

## Casos de uso

- Aceleración de inferencia de Muse-Glimmer-1.5-30B en una única RTX 4090: el borrador Q2_K reduce el consumo de VRAM frente a Q4_K_M y permite mantener decodificación especulativa activa con el objetivo en UD-Q4_K_XL; el autor reporta 127,3 t/s en `code512` frente a 130,6 t/s con Q4_K_M (diferencia del 2,5 %).
- Servicio de chat de contexto largo (128K–256K tokens): con 128K tokens de entrada el autor mide 183,3 t/s de decodificación con este borrador frente a 207,7 t/s con Q4_K_M; útil para asistentes de documentos extensos donde el cuello de botella es la prefill y no la decodificación.
- Maximización de la ventana de contexto en VRAM limitada: con `-c 950272` el borrador Q2_K cabe en 23.804 MiB de VRAM usada en una RTX 4090 con 304 MiB libres, frente a los 864K tokens que permite el Q4_K_M.
- Evaluación de configuraciones de decodificación especulativa: útil para investigadores que comparan tasas de aceptación del borrador (`da/dn`) entre cuantizaciones; el autor reporta 66,7 %–77,0 % de aceptación en 128K y 59,1 % en 512K.
- Despliegue en llama.cpp con `--parallel 1` y caché KV en Q8_0/Q8_0: escenario de un único usuario con prompts de cientos de miles de tokens, donde el ahorro de 436,6 MiB de VRAM es crítico.
- Reproducción de benchmarks de decodificación especulativa con `llama.cpp` b13517 o superior, usando los flags documentados en el quickstart del autor.

## Benchmarks y rendimiento

Datos publicados por el autor en una RTX 4090 de 24 GB con objetivo `Muse-Glimmer-1.5-30B-UD-Q4_K_XL`, `llama.cpp` b13517, `temperature=0.0` y `cache_prompt: false`:

| Test | Borrador | VRAM usada / libre (MiB) | Prefill (t/s) | Decode (t/s) | Aceptación (da/dn) |
|---|---|---|---|---|---|
| code512 (`-c 131072`) | Q4_K_M | 17.738 / 6.370 | 1.521,7 | 130,6 | 352/1105 (31,9 %) |
| code512 (`-c 131072`) | Q2_K (este repo) | 17.302 / 6.806 | 1.520,0 | 127,3 | 346/1139 (30,4 %) |
| 128K (124.023 tok) | Q4_K_M | 17.738 / 6.370 | 2.345,0 | 207,7 | 107/139 (77,0 %) |
| 128K (124.023 tok) | Q2_K (este repo) | 17.302 / 6.806 | 2.336,6 | 183,3 | 104/156 (66,7 %) |
| 256K (258.592 tok) | Q4_K_M | 23.742 / 366 | 1.925,7 | 153,4 | 104/154 (67,5 %) |
| 256K (258.592 tok) | Q2_K (este repo) | 23.306 / 802 | 1.926,2 | 160,4 | 105/147 (71,4 %) |
| 512K (517.004 tok) | Q4_K_M | 23.742 / 366 | 1.435,9 | 106,2 | 101/171 (59,1 %) |
| 512K (517.004 tok) | Q2_K (este repo) | 23.306 / 802 | 1.435,6 | 106,2 | 101/171 (59,1 %) |

Margen de contexto con caché KV Q8_0/Q8_0 en RTX 4090:

| Contexto (`-c`) | Arranque | VRAM arranque → tras carga (MiB) | Decode (t/s) |
|---|---|---|---|
| 933.888 (912K) | 2,13 s | 23.616 (492 libres) → 23.674 (434 libres) | 212,9 (105/149) |
| 950.272 (928K) | 2,08 s | 23.746 (362 libres) → 23.804 (304 libres) | 212,9 (105/149) |
| 966.656 (944K) | 2,14 s | 23.876 (232 libres) → 23.934 (174 libres) | 212,1 (105/149) |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K) en la información disponible, porque el artefacto es un borrador de decodificación y no un modelo evaluable de forma independiente.

## Requisitos de hardware

- VRAM del borrador: 1.360,12 MiB en total (1.347,64 MiB de tensores, 4,08 BPW), frente a 1.784,23 MiB del Q4_K_M oficial; ahorro de 436,6 MiB.
- GPU de referencia: una única NVIDIA RTX 4090 de 24 GB, con `-ngl 99 -ngld 99 -fit off -fa on` y sin descarga a CPU.
- En la configuración probada, el sistema completo (objetivo UD-Q4_K_XL + borrador Q2_K + caché KV Q8_0/Q8_0) ocupa 23.804 MiB con contexto de 950.272 tokens, dejando 304 MiB libres.
- Cabe en GPU de consumo de 24 GB (RTX 4090) en el escenario probado; no se han publicado mediciones para GPUs de 16 GB o inferiores ni para A100/H100.
- Motor de despliegue: `llama.cpp` b13517 o superior, con `llama-server` y los flags `--spec-type draft-dflash2 --spec-draft-n-max 7 -ctk q8_0 -ctv q8_0 -ctkd q4_0 -ctvd q4_0 -b 256 -ub 128 --parallel 1`.
- Throughput medido: 127,3–212,9 t/s de decodificación según contexto y prueba; prefill entre 1.435,6 y 2.336,6 t/s.
- Tiempo de arranque medido: 2,08–2,14 s para contextos de 912K–944K tokens.
- No se han publicado requisitos para vLLM, TGI u Ollama; el artefacto está orientado a llama.cpp.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este repo (DFlash2-Q2_K) | 2,77 B (metadatos Hub) | Lo fija el objetivo (probado 950.272 tok) | 127,3 t/s en code512; 212,9 t/s en 928K | Apache 2.0 | GGUF en HF |
| Borrador DFlash2 Q4_K_M oficial | No disponible | Lo fija el objetivo (864K en RTX 4090) | 130,6 t/s en code512; 207,7 t/s en 128K | Apache 2.0 (según repo base) | GGUF en HF (repo Unsloth) |
| Borrador DFlash2 BF16 (origen) | No disponible | No disponible | No disponible | Apache 2.0 (según repo base) | GGUF en `unsloth/Muse-Glimmer-1.5-30B-GGUF` |
| Muse-Glimmer-1.5-30B (objetivo) | 30 B (por nombre) | Probado hasta 950.272 tok con este borrador | Depende del borrador y la cuantización | Apache 2.0 (según repo base) | GGUF en HF (Unsloth) |

No se dispone de datos de otros borradores de decodificación especulativa (por ejemplo, variantes EAGLE o Medusa) en la información proporcionada, por lo que la comparativa se limita a las variantes del mismo borrador.

## Limitaciones y advertencias

- Es un borrador de decodificación especulativa, no un modelo autónomo: no puede usarse solo para generar texto; requiere el modelo objetivo Muse-Glimmer-1.5-30B.
- La cuantización Q2_K del borrador reduce la tasa de aceptación en algunos escenarios: 66,7 % frente a 77,0 % en 128K y 30,4 % frente a 31,9 % en code512, lo que se traduce en hasta un 11,7 % menos de velocidad de decodificación en 128K (183,3 frente a 207,7 t/s).
- El autor advierte de que los prompts needle de contexto largo generan 128 tokens deterministas, por lo que las cifras de aceptación en 128K–512K pueden no ser representativas de generación abierta.
- Los benchmarks se midieron con `temperature=0.0` y `cache_prompt: false`; el rendimiento puede variar con temperatura, top-p y top-k distintos (el quickstart usa `--temp 1.0 --top-p 0.95 --top-k 64 --min-p 0.0`).
- Los metadatos del Hub indican 2.772.159.744 parámetros de pesos completos, lo que no coincide con la denominación "30B" del modelo base; la discrepancia no está explicada en la información disponible.
- No se han publicado datos de idiomas soportados, sesgos ni tasas de alucinación del borrador; al ser verificado por el objetivo, el riesgo de alucinación depende del modelo objetivo.
- Licencia Apache 2.0 declarada en el repo y en la model card; no se especifican restricciones adicionales para uso comercial.
- El artefacto tiene 0 descargas y 0 likes en el momento de la consulta y fue creado el 19 de diciembre de 2026; no hay evidencia de validación por terceros.
- Requiere `llama.cpp` b13517 o superior con soporte de `--spec-type draft-dflash2`; versiones anteriores no reconocen el tipo de borrador.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/prakharprasad/Muse-Glimmer-1.5-30B-DFlash2-Q2_K-GGUF
- Modelo base GGUF (Unsloth): https://huggingface.co/unsloth/Muse-Glimmer-1.5-30B-GGUF
- Perfil del autor del blueprint de tuning en RTX 4090: https://huggingface.co/analogalok
- Repositorio de llama.cpp (motor requerido, b13517+): no se proporciona URL en la información disponible
- Paper o blog de DFlash-2 (Inco AI / Z-Lab): no se proporciona URL en la información disponible
- Paper o blog de Muse-Glimmer-1.5-30B (Meta Superintelligence Labs): no se proporciona URL en la información disponible
