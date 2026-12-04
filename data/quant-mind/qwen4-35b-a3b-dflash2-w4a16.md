# quant-mind/Qwen4-35B-A3B-DFlash2-W4A16

## Resumen

Qwen4-35B-A3B-DFlash2-W4A16 es una copia cuantizada a 4 bits del modelo borrador (draft) RadixArk/Qwen4-35B-A3B-Dflash2, empaquetada específicamente para vLLM mediante compressed-tensors en formato `pack-quantized` con kernels Marlin W4A16. No es un modelo autónomo: es un draft de decodificación especulativa diseñado para acelerar la inferencia del modelo objetivo Qwen4-35B-A3B, un MoE de 35.000 millones de parámetros totales con 3.000 millones activos. El autor es el usuario de Hugging Face quant-mind, que lo publica como build comunitario no oficial, sin afiliación con RadixArk, Qwen/Alibaba ni vLLM.

La relevancia de esta ficha es doble. Por un lado, documenta una técnica de optimización de inferencia poco habitual: un draft de decodificación especulativa que lee estados ocultos auxiliares del modelo objetivo en cinco capas concretas (19, 23, 27, 31 y 35), en lugar de predecir únicamente a partir del contexto de tokens. Por otro, muestra un caso práctico de cuantización agresiva (INT4 con grupo 128 simétrico) aplicada a un modelo auxiliar, donde los errores de peso solo penalizan la tasa de aceptación, nunca la corrección de la salida final.

El repositorio ocupa 0,4 GB y contiene 395.158.784 parámetros en safetensors. Requiere una versión parcheada de vLLM 0.34.0 y un modelo objetivo compatible, como quant-mind/Qwen4-35B-A3B-SM86-Fast. La licencia es `other` con nombre `unspecified-upstream`, heredada del repositorio fuente, que no declara licencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Draft de decodificación especulativa DFlash2 sobre transformer Qwen4 (lee estados ocultos auxiliares del target) |
| Parametros totales | 395.158.784 |
| Parametros activos | No aplica (es un draft, no un MoE) |
| Longitud de contexto | No disponible de forma independiente; depende del target (hasta 262.144 tokens en la configuración de servicio) |
| Tipos de cuantizacion | W4A16 (INT4, grupo 128, simétrico, round-to-nearest) en 36 matrices; resto en BF16 |
| Idiomas soportados | No disponibles (probado con código, prosa en inglés y prosa en portugués de Brasil) |
| Licencia | `other` / `unspecified-upstream` (el repositorio fuente no declara licencia) |
| Formato de pesos | safetensors, compressed-tensors `pack-quantized`, Marlin W4A16 |

## Arquitectura y entrenamiento

El modelo es un draft de decodificación especulativa de tipo DFlash2. Su funcionamiento consiste en predecir varios tokens candidatos que el modelo objetivo Qwen4-35B-A3B verifica en un solo paso. A diferencia de un draft convencional, este lee un estado oculto de 2.048 dimensiones procedente de las capas 19, 23, 27, 31 y 35 del target. Cada capa de Qwen4 transporta cuatro flujos residuales, y la lectura que mejor funciona en vLLM es el flujo único mezclado que consume la atención de la capa siguiente (configuración `VLLM_QWEN4_AUX_TAP=attn_in_next`). Con el draft en BF16 y 7 tokens especulativos, esa lectura produce 3,26 tokens por paso de verificación, frente a 2,40 con el mezclador del LM-head, 2,36 con la media de los cuatro flujos y 1,08 con la salida de la MLP.

La cuantización afecta a 36 matrices: la capa `fc` y, en las cinco capas auxiliares, las proyecciones `q/k/v/o_proj` y `gate/up/down_proj`. Se aplicó INT4 con grupo 128 simétrico y redondeo al más cercano, sin datos de calibración. El error relativo medio de los pesos es 0,122 (0,169 en `fc`). El selector de candidatos (dos codebooks de 248.320 x 256), los kernels convolucionales agrupados y las normas permanecen en BF16. El tamaño pasa de 0,74 GiB a 0,38 GiB. No se dispone de información sobre el dataset de entrenamiento del draft original ni sobre si hubo RLHF o DPO.

## Capacidades

- Generación de tokens candidatos para decodificación especulativa sobre el target Qwen4-35B-A3B; no genera texto de forma autónoma.
- Aceleración de decodificación en cargas de código: +35 a +40 % de throughput frente al MTP nativo del target.
- Aceleración en prosa en inglés: aproximadamente +15 % frente al MTP nativo.
- Rendimiento neutro en prosa en portugués de Brasil (empate con el MTP nativo).
- Mantiene la corrección del target: los errores del draft solo reducen la aceptación, no alteran la salida verificada.
- Compatible con tool calling del target: en las pruebas, llamada forzada con comando hostil al shell 4/4, llamadas opcionales 9 correctas y 1 malformada de 10, con 10/10 controles sin llamada.
- Compatible con razonamiento del target: GSM8K 195/200 con el draft (197-198 sin él).
- Soporte de contexto largo a través del target: 202-228 tok/s tras un prompt de 12.600 tokens y 220-243 tok/s tras uno de 224.000 tokens.
- Conversation multi-turno con caché de prefijo: 91-99,8 % de tokens cacheados en una conversación de 8 turnos.

## Casos de uso

- Aceleración de servidores de código en producción: el draft aporta la mayor ganancia en generación de código (+35 a +40 % sobre MTP), por lo que encaja en asistentes de programación o pipelines de CI/CD que ya sirvan Qwen4-35B-A3B con vLLM y necesiten reducir la latencia de decodificación sin cambiar de modelo objetivo.
- Despliegue en dos RTX 3090 sin NVLink: la configuración medida usa TP2, 270 W por tarjeta y fp8 en la KV del target; el draft en 4 bits libera 0,19 GiB por tarjeta y amplía el pool de KV de 705.020 a 734.328 tokens, lo que permite sesiones más largas en hardware de consumo.
- Razonamiento matemático con verificación: en GSM8K el sistema con draft obtiene 195/200 frente a 197-198 sin él, de modo que puede usarse en asistentes de resolución de problemas donde la velocidad importa y una pérdida mínima de precisión es aceptable.
- Agentes con tool calling: el target mantiene la selección de herramientas (parser `qwen3_coder`) y el draft acelera el bucle de decisión; útil en agentes que encadenan varias llamadas a funciones por turno.
- Conversaciones largas con caché de prefijo: con `--enable-prefix-caching` y bloques de 2.304 tokens, el sistema reutiliza entre el 91 % y el 99,8 % de tokens en conversaciones de 8 turnos, adecuado para atención al cliente o asistentes documentales multi-turno.
- Procesamiento de documentos extensos: con prompts de 224.000 tokens el sistema sostiene 220-243 tok/s, lo que permite resumir o analizar repositorios y expedientes largos en una sola pasada.
- Investigación en decodificación especulativa: el repositorio incluye el parche `qwen4_exp-aux-hidden-states.patch` y datos comparativos de cinco estrategias de lectura de estados ocultos, lo que lo convierte en una base reproducible para estudiar taps auxiliares en vLLM.

## Benchmarks y rendimiento

Mediciones del autor en dos RTX 3090 a 270 W, TP2, sin NVLink, KV del target en fp8, un stream, solo texto. Target: quant-mind/Qwen4-35B-A3B-SM86-Fast (expertos y LM head en INT4). Runtime: HyperQwen `de39ebdf` (vLLM 0.34.0) con dos parches. Prompts reales: 6 de código a temperatura 1.0, los mismos 6 greedy, 3 de prosa en portugués de Brasil y 3 en inglés; 700 tokens cada uno, en caliente. Cada rama se ejecutó dos veces.

| Especulación | Código T 1.0 | Código greedy | Prosa PT-BR | Prosa EN | Geomean | Tokens por paso |
|---|---|---|---|---|---|---|
| MTP nativo, 2 tokens | 217,3 / 221,3 | 240,3 / 244,7 | 206,2 / 208,5 | 198,1 / 203,6 | 214,9 / 219,0 | 2,20 / 2,22 |
| DFlash2 BF16 (fuente), 7 tokens | 308,8 / 291,0 | 336,2 / 322,6 | 216,8 / 188,1 | 253,9 / 226,2 | 274,9 / 251,4 | 3,41 / 3,16 |
| DFlash2 W4A16 (este repo), 7 tokens | 291,0 / 289,1 | 327,9 / 327,6 | 197,2 / 225,0 | 230,7 / 233,3 | 256,7 / 265,5 | 3,17 / 3,22 |

Conclusiones declaradas por el autor: frente al draft BF16 hay empate en velocidad (261 vs 263 tok/s de geomean; dos ejecuciones de una misma rama difieren hasta un 9 %), y la ganancia del 4 bits es de memoria (0,19 GiB menos por tarjeta y pool KV de 734.328 frente a 705.020 tokens). Frente al MTP nativo, la mejora es de aproximadamente +21 % de geomean, concentrada en código (+35 a +40 %), con +15 % en prosa inglesa y empate en prosa portuguesa.

Pruebas de calidad con el draft activo: llamada forzada a herramienta con comando hostil al shell 4/4; llamadas opcionales 9 correctas y 1 malformada de 10, con 10/10 controles sin llamada; GSM8K 195/200 (197-198 sin el draft); conversación de 8 turnos con 91-99,8 % de tokens cacheados.

## Requisitos de hardware

- VRAM del draft: 0,38 GiB en disco (W4A16); en las mediciones libera 0,19 GiB por tarjeta frente al draft BF16.
- Configuración medida: 2 x RTX 3090 (sm86) a 270 W, tensor-parallel 2, backend `mp`, sin NVLink.
- VRAM total del sistema: depende del target Qwen4-35B-A3B; en la configuración de referencia se usa `--gpu-memory-utilization 0.82` con KV en fp8.
- Cabe en GPU de consumo: sí, el draft está pensado para sm86 (RTX 3090); el target completo requiere reparto entre varias tarjetas.
- Despliegue: vLLM 0.34.0 parcheado con `qwen4_exp-quant-head-draft-vocab.patch` (del repo SM86-Fast) y `reproduce/qwen4_exp-aux-hidden-states.patch`; runtime HyperQwen. No se mencionan llama.cpp, Ollama ni TGI.
- Throughput medido: 256,7-265,5 tok/s de geomean en decodificación; 202-228 tok/s tras prompt de 12,6k tokens y 220-243 tok/s tras prompt de 224k tokens.
- Restricciones de configuración: `--block-size 2304` obligatorio con 7 tokens de draft, KV del draft en BF16 y atención del draft en `FLASH_ATTN`.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto | Rendimiento (geomean, tok/s) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| DFlash2 W4A16 (este repo) | Draft DFlash2 INT4 | 395 M | Depende del target (hasta 262.144) | 256,7 / 265,5 | `other` / `unspecified-upstream` | Hugging Face, vLLM parcheado |
| DFlash2 BF16 (RadixArk) | Draft DFlash2 BF16 | No disponible | Depende del target | 274,9 / 251,4 | No declarada | Hugging Face |
| MTP nativo de Qwen4-35B-A3B | Draft integrado en el target | No disponible | Igual que el target | 214,9 / 219,0 | La del target | Incluido en el target |

La comparación relevante es interna al ecosistema Qwen4: el draft W4A16 iguala en velocidad al BF16 con menos memoria y supera al MTP nativo en aproximadamente un 21 % de media. No se dispone de datos frente a drafts de otras familias.

## Limitaciones y advertencias

- No es un modelo autónomo: sin un target Qwen4-35B-A3B compatible no produce salidas útiles.
- Requiere vLLM 0.34.0 parcheado; la versión sin parches rechaza `method: dflash` para targets Qwen4 y no expone estados ocultos auxiliares.
- Licencia ambigua: el repositorio fuente no declara licencia y este derivado se publica como `other` sin conceder derechos adicionales; el uso comercial queda condicionado a lo que RadixArk establezca.
- Build comunitario no oficial, sin afiliación con RadixArk, Qwen/Alibaba ni vLLM; sin garantías de mantenimiento.
- Sin datos de calibración en la cuantización: el error de pesos (0,122 de media relativa) solo afecta a la aceptación, pero reduce ligeramente el rendimiento frente al BF16 en algunas cargas.
- Idiomas no declarados formalmente; las pruebas se limitan a código, inglés y portugués de Brasil, con empate en este último frente al MTP.
- Throughput sensible a la carga: dos ejecuciones de una misma rama difieren hasta un 9 %.
- La ganancia depende del tipo de contenido: fuerte en código, moderada en prosa inglesa y nula en prosa portuguesa.
- No se han publicado resultados de benchmarks estándar (MMLU, HumanEval) para el draft; los datos de GSM8K corresponden al sistema completo con target.
- La configuración de servicio exige parámetros concretos (`--block-size 2304`, KV del draft en BF16, `FLASH_ATTN`); desviarse de ellos puede romper la decodificación especulativa.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/quant-mind/Qwen4-35B-A3B-DFlash2-W4A16
- Modelo base (draft BF16): https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
- Modelo objetivo Qwen4-35B-A3B: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Target cuantizado de referencia: https://huggingface.co/quant-mind/Qwen4-35B-A3B-SM86-Fast
- Runtime HyperQwen: https://github.com/syv-ai/HyperQwen
- Parche de estados ocultos auxiliares: `reproduce/qwen4_exp-aux-hidden-states.patch` (incluido en el repositorio)
- Parche de vocabulario del draft: `qwen4_exp-quant-head-draft-vocab.patch` (del repositorio SM86-Fast)
