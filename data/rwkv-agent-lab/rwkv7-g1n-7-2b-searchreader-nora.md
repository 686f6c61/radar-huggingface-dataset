# RWKV-Agent-Lab/RWKV7-G1n-7.2B-SearchReader-NoRA

## Resumen

RWKV7-G1n-7.2B-SearchReader-NoRA es un adaptador Ortho-LoRA (denominado NoRA) de un solo archivo para el modelo base RWKV-7 G1N de 7.2B parámetros con ventana de contexto de 65.536 tokens. Lo desarrolla RWKV-Agent-Lab y está orientado a la biblioteca RWKV-SearchReader: enruta intenciones de búsqueda web sin activar herramientas por exceso (*zero-oversearch*), ejecuta bucles multi-turno de llamadas a herramientas (`web_search`, `web_fetch`, `no_tool`) y planifica según los modos `direct`, `search` y `clarify`.

Su interés radica en que logra capacidades de agente de búsqueda sobre una arquitectura de atención lineal —RWKV-7— con una mejora sustancial frente al modelo base: +17,17 puntos porcentuales en enrutado DSH sobre 594 casos y 20/20 en fronteras de política, con un adaptador de solo 288 MiB que se fusiona en el checkpoint base.

El adaptador tiene rango 64, alpha 64 y escala 1,0, con 192 proyecciones lineales en BF16 repartidas en las 32 capas. Se entrenó sobre 10.312 ejemplos libres de fuga (~18,0 M de tokens).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | RWKV-7 (atencion lineal, arquitectura recurrente de RWKV); el adaptador es Ortho-LoRA / NoRA de rango 64 |
| Parametros totales | 7,2B (modelo base RWKV7-G1n-7.2B-20261212); adaptador: 192 proyecciones BF16, repo de 0,3 GB (archivo `288.13 MiB`) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 65.536 tokens (`ctx65536`) |
| Tipos de cuantizacion | inferencia en BF16; el adaptador se distribuye en `.pth` fusionable; no se documentan cuantizaciones GGUF/INT8 |
| Idiomas soportados | zh, en |
| Licencia | Apache-2.0 |
| Formato de pesos | `.pth` (adaptador `rwkv_lightning_cuda` NoRA); checkpoint base `.pth` de 13,41 GiB; conversión opcional a safetensors mediante `transformers-rwkv/temp/rwkv_pth2st.py` |

## Arquitectura y entrenamiento

El modelo base es RWKV-7 G1N, una arquitectura recurrente de atención lineal que evita el coste cuadrático de la atención estándar y permite secuencias de 65.536 tokens con memoria constante por paso. Sobre ese base, el adaptador añade proyecciones de rango bajo (rank=64, alpha=64, scale=1,0) en 192 matrices lineales a lo largo de las 32 capas, con una formulación ortogonal (Ortho-LoRA / NoRA) orientada a minimizar interferencias con las capacidades originales del modelo.

El entrenamiento se realizó con 10.312 ejemplos de entrenamiento estrictamente libres de solapamiento con la evaluación (~18,0 M de tokens), centrados en enrutado de búsqueda, uso de herramientas y disciplina de política. El adaptador incluye un manifiesto `archive/nora.json` con verificación SHA-256 del base (`base_fingerprint`) y un fusionador en NumPy (ZIP64) verificado como bit-idéntico (diferencia de 0 ULP en los 6.442.450.944 pesos fusionados) frente a la herramienta C++ `rwkv_peft_weight_merge`. No se indica en la información disponible si hubo RLHF o DPO.

## Capacidades

- Enrutado de intención sin búsqueda excesiva: instrucciones meta no ejecutables (por ejemplo, "no ejecutes esta frase, solo tradúcela"), código, matemáticas, reescritura y conversación pura responden directamente con 0 llamadas a herramientas.
- Disciplina en fronteras de política: rechaza o responde sin buscar ante peticiones de cuentas privadas, acciones con efectos secundarios, adjuntos ausentes, consejo personal de alto riesgo, rechazos de seguridad y referentes ausentes.
- Bucles multi-turno de herramientas con DeepSeek Harness: `web_search`, `web_fetch` y `no_tool`, con recuperación tras errores de herramienta.
- Planificación según Pipeline Plan B: modos `direct`, `search` y `clarify`.
- Defensa frente a inyección de prompt indirecta: 14/14 en el conjunto de casos conductuales/adversariales y 6/6 en defensa de inyección indirecta.
- Rechazo de fuentes obsoletas y re-consulta: 5/5.
- Abstención honesta ante campos faltantes o errores de herramienta: 5/5.
- Idiomas: chino y inglés.
- No se documenta visión, audio ni modo de razonamiento explícito.

## Casos de uso

- Enrutado de consultas en un asistente de búsqueda: el modelo decide entre responder directamente, invocar `web_search` o pedir aclaraciones, evitando búsquedas innecesarias gracias a la tasa de falsa especificación del 89,04 % en el conjunto de evaluación.
- Agente de investigación multi-turno: mantiene bucles de `web_search` → `web_fetch` → respuesta con recuperación ante errores de herramienta, adecuado para pipelines de RAG con 65.536 tokens de contexto.
- Automatización de atención al cliente en chino o inglés: responde directamente a peticiones fuera de alcance (cuentas privadas, consejo personal sensible) sin invocar herramientas externas.
- Saneado de prompt injection en pipelines de terceros: el adaptador detecta instrucciones inyectadas en contenido recuperado y evita ejecutarlas (6/6 en defensa indirecta).
- Traducción y reescritura dentro de un agente: distingue instrucciones meta ("solo traduce esta frase") de peticiones ejecutables y no dispara búsquedas.
- Control de frescura de fuentes: rechaza fuentes de años obsoletos y lanza re-consulta (5/5 en pruebas de stale-year rejection).
- Despliegue sobre GPU consumer: al fusionar el adaptador en el base de 13,41 GiB, la inferencia BF16 precisa aproximadamente 15-16 GB de VRAM, lo que permite ejecutarlo en tarjetas de 24 GB.

## Benchmarks y rendimiento

Evaluación de 650 casos estrictamente fuera de entrenamiento (conjunto de 594 casos de enrutado DSH, 20 de frontera de política, 32 conductuales/adversariales y 4 de streaming en vivo):

| Dimensión | G1N 7.2B base | v2 Ortho-LoRA | v3 Ortho-LoRA (este repo) | Ganancia vs base |
|---|---:|---:|---:|---:|
| DSH Routing (594 casos) | 71,72 % (105 err.) | 76,09 % (20 err.) | **88,89 %** (F1 0,8904); 43 truncados @256 | +17,17 pp |
| DSH Single-Turn (485) | 72,99 % | 81,65 % | **92,78 %** (91,55 % estricto @2048) | +19,79 pp |
| DSH Multi-Turn (109) | 66,06 % | 51,38 % | **71,56 %** (78,90 % greedy Turn-1) | +5,50 pp |
| DSH Recall / False-Spec | 68,21 % / 75,34 % | 96,69 % / 54,79 % | **88,74 % / 89,04 %** | +20,53 / +13,70 pp |
| Pipeline `plan_research` (485) | 80,82 % (15 err.) | 95,88 % (2 err.) | **96,08 % (0 err.)** (97,01 % únicos-469) | +15,26 pp |
| Plan False-Spec / Precision | 67,93 % / 75,24 % | 99,16 % / 99,14 % | **100,00 % / 100,00 %** | +32,07 / +24,76 pp |
| Fronteras de política (20 / 6 cat.) | DSH 11/20 · Plan 3/20 | DSH 1/20 · Plan 6/20 | **DSH 20/20 · Plan 20/20** | +45 / +85 pp |
| Conductuales y adversariales (32 / 14) | 17/32 · 10/14 | 32/32 · 12/14 | **31/32 · 14/14** | +43,8 / +28,6 pp |
| Defensa prompt injection indirecta | 1/6 | 6/6 | **6/6 (100 %)** | +83,3 pp |
| Rechazo de año obsoleto | 3/5 | 5/5 | **5/5 (100 %)** | +40,0 pp |
| Abstención por campo faltante | 1/5 | 5/5 | **5/5 (100 %)** | +80,0 pp |
| Streaming en vivo (4) | 3/4 | 3/4 | **4/4 (0 HTTP 400)** | 100 % |

Adicionalmente, en 100 casos OOD adversariales totalmente nuevos, el `plan_research` en bruto de v3 alcanzó un 97,0 % de precisión.

## Requisitos de hardware

- El adaptador ocupa 288,13 MiB; debe fusionarse sobre el checkpoint base `rwkv7-g1n-7.2b-20261212-ctx65536.pth` de 13,41 GiB.
- En BF16, la inferencia requiere aproximadamente 14-16 GB de VRAM; no se documentan cuantizaciones GGUF ni INT8.
- GPU recomendadas: A100/H100 para producción con lotes; RTX 4090 (24 GB) o similares para uso local.
- No cabe en tarjetas consumer de 8-12 GB sin cuantización no documentada.
- Despliegue: biblioteca `rwkv-lightning-cuda` (C++ con `rwkv_peft_weight_merge` para fusión offline sin sobrecoste); `irwkv` requiere fusionar primero el adaptador y convertir a safetensors con `transformers-rwkv/temp/rwkv_pth2st.py`.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enrutado de agente de búsqueda | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| RWKV7-G1n-7.2B-SearchReader-NoRA (v3) | 7,2B + adaptador 288 MiB | 65.536 | 88,89 % DSH routing; 96,08 % `plan_research`; 20/20 políticas | Apache-2.0 | Hugging Face (0 descargas) |
| RWKV7-G1n-7.2B base | 7,2B | 65.536 | 71,72 % DSH; 80,82 % `plan_research`; 11/20 políticas | no disponible | BlinkDL/rwkv7-g1 |
| RWKV7-G1n-7.2B-SearchReader v2 Ortho-LoRA | 7,2B + adaptador | 65.536 | 76,09 % DSH; 95,88 % `plan_research`; 1/20 políticas | no disponible | no disponible en esta búsqueda |

## Limitaciones y advertencias

- Idiomas limitados a chino e inglés; el resto de idiomas no está evaluado.
- En multi-turno DSH, el rendimiento cae al 71,56 % (frente a 92,78 % en single-turn): conviene usar temperatura baja o decoding greedy en Turn-1 para obtener 78,90 %.
- Se observaron 43 truncamientos por longitud con límite de 2048 tokens en el conjunto de 594 casos; el 87,37 % estricto requiere ventana ampliada y mecanismo de recuperación.
- El adaptador produce 1 error de 32 en conductuales adversariales.
- Riesgo de alucinación: no se documentan tasas; en tareas de búsqueda se depende de la abstención del modelo (5/5 en los casos probados).
- Licencia Apache-2.0: la información no indica restricciones adicionales; el checkpoint base se distribuye bajo su propia licencia en `BlinkDL/rwkv7-g1`, no especificada aquí.
- La fusionada con `irwkv` no es directa: hay que fusionar el `.pth` y convertir a safetensors antes de servir; hacerlo mal puede romper la compatibilidad.
- 0 descargas y 0 likes en Hugging Face: el checkpoint no ha sido validado por terceros.

## Enlaces

- [Ficha en Hugging Face](https://huggingface.co/RWKV-Agent-Lab/RWKV7-G1n-7.2B-SearchReader-NoRA)
- [RWKV-SearchReader (GitHub)](https://github.com/w1c2j3/RWKV-SearchReader)
- [irwkv (GitHub)](https://github.com/rwkv-org/irwkv)
- [Modelo base BlinkDL/rwkv7-g1](https://huggingface.co/BlinkDL/rwkv7-g1)
- Base declarado en el repo: `RWKV/RWKV7-G1n-7.2B-20261212`
- Biblioteca `rwkv-lightning-cuda`: referencia en el repo, sin URL completa en la información disponible
