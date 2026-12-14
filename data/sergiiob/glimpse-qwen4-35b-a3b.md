# SergiioB/Glimpse-Qwen4-35B-A3B

## Resumen

Glimpse v1 (SergiioB/Glimpse-Qwen4-35B-A3B) es un modelo borrador de decodificación especulativa (speculative drafter) alineado con EXL3, cuantizado en W4A16-QAT, diseñado para acelerar la inferencia del modelo base Qwen/Qwen4-35B-A3B en el motor xe-serve. No es un modelo generativo autónomo, sino un componente auxiliar que propone tokens candidatos que el modelo objetivo verifica, manteniendo paridad bit-exacta (ndiff = 0) con la distribución del modelo grande. Lo desarrolla el autor independiente SergiioB y se publica bajo licencia Apache-2.0.

El modelo resuelve el coste de VRAM y el throughput de la decodificación especulativa en hardware Intel Arc, concretamente en una GPU Intel Arc Pro B70. Frente al drafter de referencia Stock DFlash-2 (0,61 GiB), Glimpse v1 ocupa 0,26 GiB en VRAM con concurrencia C=1 (reducción del 57 %) y 0,45 GiB con C=8, sin necesidad de variables de entorno adicionales. Emplea un micro-decodificador causal AR32 alojado en RAM del host (gru_attn_v1, top_k=64), un anillo de copia de sufijos hash de 16K con coste O(1), una puerta de inyección (inj_gate) y slot_pos_embed.

Es relevante ahora porque demuestra que la decodificación especulativa sin pérdida puede ejecutarse con un consumo de VRAM muy reducido en GPUs de consumo y profesionales de Intel, liberando memoria para caché MoE y contextos largos. El modelo base Qwen4-35B-A3B es un MoE de 35B de parámetros totales y 3B activos (según su nomenclatura), aunque los metadatos del Hub reportan 397.869.712 parámetros de pesos completos para este repositorio, lo que corresponde al drafter y no al modelo objetivo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Micro-decodificador causal AR32 (gru_attn_v1, top_k=64) con anillo de copia de sufijos hash de 16K, inj_gate y slot_pos_embed; drafter de decodificación especulativa alineado a EXL3 |
| Parametros totales | 397.869.712 (pesos del repositorio del drafter); el modelo objetivo Qwen4-35B-A3B es MoE de 35B totales |
| Parametros activos | No disponible para el drafter; el modelo objetivo declara 3B activos por su nomenclatura A3B |
| Longitud de contexto | Hasta 262.144 tokens (max-seq en xe-serve); offsets rotatorios entrenados de 0 a 256K |
| Tipos de cuantizacion | W4A16 g128 (QAT con STE); proyecciones INT8 opcionales (XE_DFLASH_W4=0); objetivo EXL3 4.17bpw; kv-quant int8 |
| Idiomas soportados | en, es, zh, fr, de, ja, pt, ko |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

Glimpse v1 es un drafter de decodificación especulativa que no genera texto de forma autónoma, sino que propone tokens candidatos para que el modelo objetivo Qwen4-35B-A3B los verifique. Su núcleo es un micro-decodificador causal AR32 (gru_attn_v1) con top_k=64 que reside en RAM del host (zero-VRAM) y se combina con un anillo de copia de sufijos basado en hash de 16K con coste O(1), una puerta de inyección (inj_gate) y embeddings de posición por slot (slot_pos_embed). Esta combinación permite reutilizar sufijos ya generados sin recomputación, lo que explica las ganancias de throughput en contextos largos.

El entrenamiento se realizó con QAT bit-exacto en W4A16 g128 mediante estimador de gradiente recto (STE) sobre distribuciones del objetivo EXL3 4.17bpw en modo on-policy exacto, con parámetros de muestreo T=1.0, top_p=0.95 y top_k=20. El corpus de entrenamiento cubre 7 dominios en inglés (think, math, refactor, code_edit, code, json_tools, prose), 7 idiomas adicionales (ES, ZH, FR, DE, JA, PT, KO) y offsets rotatorios de 0 a 256K. La verificación de paridad bit-exacta reporta ndiff = 0 en 0/14 casos (C=1, 7 dominios ingleses y 7 idiomas), 0/4 en C=4 y 0/1 en la prueba de compatibilidad XeBit4.9. El modelo se inicializó desde RadixArk/Qwen4-35B-A3B-Dflash2 y se alineó al objetivo Qwen/Qwen4-35B-A3B.

## Capacidades

- Decodificación especulativa sin pérdida (bit-exact lossless): mantiene paridad ndiff = 0 con la distribución del modelo objetivo bajo muestreo real (T=1.0, top_p=0.95, top_k=20).
- Aceleración de inferencia para el modelo objetivo Qwen4-35B-A3B en el motor xe-serve, con ganancias de throughput medidas en 7 dominios ingleses y 7 idiomas.
- Soporte de contextos largos: escala de 4K a 128K tokens con ganancia creciente frente al drafter de referencia (hasta +18.5 % en 128K).
- Multilingüismo: entrenado y verificado en en, es, zh, fr, de, ja, pt y ko.
- Bajo consumo de VRAM: 0,26 GiB con C=1, 0,45 GiB con C=8 y 0,20 GiB en simulación de capacidad de 12 GB.
- Integración con caché MoE: en escenarios de VRAM limitada libera espacio para slots de caché MoE globales (+121 slots en la prueba de 11,2 GiB).
- Compatibilidad con cuantización INT8 opcional de proyecciones (XE_DFLASH_W4=0) y kv-quant int8.
- No dispone de capacidades propias de generación de texto, visión, audio ni tool calling; estas residen en el modelo objetivo.

## Casos de uso

- Aceleración de inferencia en producción sobre Intel Arc: desplegar xe-serve con el modelo objetivo EXL3 y Glimpse v1 como drafter permite elevar el throughput de 124,32 a 280,69 tok/s en inglés (media de 70 prompts) manteniendo la salida idéntica al modelo sin drafter.
- Servicio multilingüe con latencia ajustada: en los 7 idiomas soportados se obtienen ganancias del +0,5 % al +8,0 % frente al drafter de referencia, adecuado para asistentes conversacionales en español, chino, francés, japonés, coreano, portugués y alemán.
- Procesamiento de documentos largos: con 128K tokens de contexto el modelo alcanza 163,71 tok/s frente a 138,19 del drafter de referencia (+18,5 %), lo que lo hace apto para análisis de contratos, informes o bases de código extensas.
- Despliegue en GPUs con 12 GB de VRAM: la reducción del 70 % en VRAM del drafter libera espacio para caché MoE, permitiendo 139,55 tok/s frente a 120,22 del drafter de referencia (+16,1 %) en simulaciones de capacidad de 11,2 GiB.
- Generación de código y refactorización: los dominios code (+17,5 %), json_tools (+11,6 %) y refactor (+5,2 %) muestran ganancias concretas, útil en pipelines de CI/CD que invocan al modelo para revisión o edición de código.
- Razonamiento y matemáticas con modo thinking: los dominios think (+8,2 %) y math (+7,7 %) se benefician de la aceleración sin alterar la salida, adecuado para asistentes de resolución de problemas paso a paso.
- Investigación en decodificación especulativa: el modelo sirve como referencia reproducible para estudiar QAT W4A16, alineación a distribuciones EXL3 y paridad bit-exacta en hardware Intel.

## Benchmarks y rendimiento

Resultados verificados en vivo en 1× Intel Arc Pro B70 con EXL3 4.17bpw y muestreo real (T=1.0, top_p=0.95, top_k=20). El modo greedy se reserva para la verificación de ndiff = 0.

Rendimiento en 7 dominios ingleses (70 prompts retenidos, K=7), en tok/s:

| Dominio | Serial EXL3 | Stock DFlash-2 (0,61 GiB) | Glimpse v1 (0,26 GiB) | vs Stock |
|---|---:|---:|---:|---:|
| think | 125,75 | 304,55 | 329,41 | +8,2 % |
| math | 123,78 | 284,51 | 306,30 | +7,7 % |
| refactor | 123,67 | 289,70 | 304,78 | +5,2 % |
| code_edit | 124,24 | 303,13 | 301,22 | -0,6 % |
| code | 125,48 | 245,91 | 288,89 | +17,5 % |
| json_tools | 122,33 | 236,63 | 264,08 | +11,6 % |
| prose | 124,99 | 153,44 | 170,14 | +10,9 % |
| Overall EN (70 prompts) | 124,32 | 259,70 | 280,69 | +8,1 % |

Rendimiento multilingüe (70 prompts retenidos, K=7, 7/7 victorias), en tok/s:

| Idioma | Serial EXL3 | Stock DFlash-2 | Glimpse v1 | vs Stock |
|---|---:|---:|---:|---:|
| es | 125,57 | 185,18 | 192,25 | +3,8 % |
| zh | 120,53 | 187,97 | 189,00 | +0,5 % |
| fr | 117,73 | 173,28 | 187,08 | +8,0 % |
| ja | 124,93 | 164,46 | 174,46 | +6,1 % |
| ko | 124,10 | 167,75 | 174,33 | +3,9 % |
| pt | 124,48 | 157,39 | 168,81 | +7,3 % |
| de | 117,88 | 148,96 | 160,23 | +7,6 % |
| Overall ML (70 prompts) | 122,18 | 169,28 | 178,02 | +5,2 % |

Escalado de contexto completo (4K a 128K, --kv-quant int8, muestreo real), en tok/s:

| Contexto | Prompt tokens | Serial EXL3 | Stock DFlash-2 | Glimpse v1 | vs Stock |
|---|---:|---:|---:|---:|---:|
| 4K | 4.002 | 121,12 | 164,19 | 161,40 | -1,7 % |
| 16K | 16.183 | 118,98 | 154,06 | 172,62 | +12,0 % |
| 32K | 32.433 | 118,32 | 157,38 | 158,41 | +0,7 % |
| 64K | 65.029 | 118,00 | 161,28 | 166,22 | +3,1 % |
| 128K | 123.220 | 106,35 | 138,19 | 163,71 | +18,5 % |

Capacidad con VRAM limitada a 12 GB (simulación en B70 con 11,2 GiB, --moe-cache-slots auto, XeBit4.9): Stock DFlash-2 (0,67 GiB) alcanza 120,22 tok/s; Glimpse v1 (0,20 GiB, -70 % VRAM, +121 slots de caché MoE global) alcanza 139,55 tok/s (+16,1 %).

## Requisitos de hardware

- VRAM del drafter: 0,26 GiB con C=1, 0,45 GiB con C=8 y 0,20 GiB en el escenario de capacidad de 12 GB; el micro-decodificador AR32 reside en RAM del host.
- VRAM del modelo objetivo: no disponible en la información proporcionada; depende de la cuantización EXL3 4.17bpw y del contexto.
- GPU verificada: 1× Intel Arc Pro B70 (benchmarks en vivo). Otras GPUs Intel Arc no están verificadas en la información disponible.
- Cabe en GPU de consumo con 12 GB de VRAM según la simulación de capacidad reportada, siempre que el modelo objetivo se ajuste a ese presupuesto mediante cuantización.
- Despliegue: motor xe-serve con los flags --dflash, --dflash-k 7, --kv-quant int8 y --max-seq 262144. No se documentan opciones para vLLM, llama.cpp, Ollama ni TGI.
- Throughput estimado: 280,69 tok/s en inglés (media de 70 prompts), 178,02 tok/s en multilingüe y 163,71 tok/s a 128K de contexto, con K=7.
- Latencia: no disponible de forma desagregada; los datos publicados son de throughput.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto | Rendimiento (overall EN) | VRAM del drafter | Licencia | Disponibilidad |
|---|---|---|---:|---:|---:|---|---|
| Glimpse v1 (Qwen4-35B-A3B) | Drafter especulativo EXL3 | 397,9 M (drafter) | 262.144 | 280,69 tok/s | 0,26 GiB (C=1) | Apache-2.0 | Hugging Face |
| Stock DFlash-2 | Drafter especulativo | No disponible | No disponible | 259,70 tok/s | 0,61 GiB (C=1) | No disponible | Referencia del autor |
| Serial EXL3 (sin drafter) | Inferencia directa | Modelo objetivo | 262.144 | 124,32 tok/s | No aplica | Apache-2.0 (base) | Hugging Face |
| RadixArk/Qwen4-35B-A3B-Dflash2 | Drafter origen | No disponible | No disponible | No disponible | No disponible | No disponible | Hugging Face |

La comparación se limita a los componentes citados en la model card; no se dispone de datos de otros drafters de terceros para Qwen4-35B-A3B.

## Limitaciones y advertencias

- El modelo es un drafter, no un generador autónomo: requiere el modelo objetivo Qwen4-35B-A3B en EXL3 4.17bpw y el motor xe-serve para funcionar; no puede usarse de forma independiente.
- La paridad bit-exacta se verificó en 0/14 casos con C=1, 0/4 con C=4 y 0/1 en la prueba XeBit4.9; no cubre todos los dominios, idiomas ni parámetros de muestreo posibles.
- El rendimiento se midió exclusivamente en 1× Intel Arc Pro B70; no hay datos para otras GPUs Intel, NVIDIA o AMD, por lo que la extrapolación no está respaldada.
- En el contexto de 4K se observa una ligera regresión (-1,7 % frente al drafter de referencia) y en code_edit un -0,6 %; el rendimiento no es uniformemente superior.
- El escenario de 12 GB de VRAM es una simulación de capacidad, no una medición en hardware real de 12 GB.
- Riesgo de alucinación: no aplica directamente al drafter, pero la salida final depende del modelo objetivo y hereda sus sesgos y errores.
- Sesgos conocidos: no disponibles en la información proporcionada.
- Licencia Apache-2.0 permite uso comercial, pero el modelo base Qwen4-35B-A3B y el drafter origen RadixArk deben verificarse por separado en cuanto a sus términos.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y fue creado y actualizado el 2026-12-13; se trata de una publicación muy reciente y sin validación comunitaria.
- No se documentan garantías de mantenimiento, soporte ni compatibilidad con versiones futuras de xe-serve.

## Enlaces

- Hugging Face: https://huggingface.co/SergiioB/Glimpse-Qwen4-35B-A3B
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Drafter origen: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
- Repositorio del motor: https://github.com/SergiioB/xe-serve
