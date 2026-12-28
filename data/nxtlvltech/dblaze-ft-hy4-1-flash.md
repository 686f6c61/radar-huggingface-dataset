# nxtlvltech/DBlaze-FT-Hy4.1-Flash

## Resumen

`DBlaze-FT-Hy4.1-Flash` (V3, también denominado `V3-Stage2-ConfCal-FINAL`) es un *drafter* especulativo (modelo borrador) afinado por `nxtlvltech` sobre el borrador `DFly2.1` de Tencent, diseñado para acelerar la decodificación de `tencent/Hy4.1-flash-INT4` (modelo "flash" en cuantización INT4 de Tencent). No es un modelo generativo independiente: su función es proponer tokens candidatos que el modelo principal verifica, un esquema *lossless* por construcción.

El problema que resuelve es el cuello de botella de memoria y de aceptación en inferencia especulativa: el `DFly2.1` de serie propone en exceso y tiene una calibración de confianza defectuosa. El V3 se entrenó con dos etapas de *entropy snapping* (KL + TV(p_0.95)) y calibración de la cabeza de confianza sobre 11.989 secuencias multidominio, logrando un descenso del 40,7 % en el error de confianza (Brier) y un aumento del 4,0 % en aceptación greedy (de 3,65 a 3,79 tokens por paso) frente al borrador de serie, con un encaje exacto en el esquema `dfly21.safetensors` (131 de 131 claves).

Es relevante porque, según las mediciones del autor con `B-Line v1.5.7`, el borrador consume solo 0,45 GiB de VRAM y alcanza 117,5 tok/s de pico (73,7 tok/s de media en suite no vista, T=1.0) sobre una única Intel Arc Pro B70 de 32 GB, es decir, un 2,89× de pico frente a la decodificación sin borrador. Es un modelo nicho, orientado a despliegues con hardware Intel Arc y al *runtime* B-Line, no a un uso generalista.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Drafter especulativo `DFly2.1` (modelo borrador; arquitectura base no detallada) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible (el contexto de 135.168 tokens de la sección de inicio rápido corresponde al modelo principal, no al borrador) |
| Tipos de cuantizacion | no disponible (artefacto en `safetensors`; el pack principal referenciado usa IQ2_XXS e INT4) |
| Idiomas soportados | no disponibles |
| Licencia | `tencent-hy-1.0` (campo `license: other` con `license_name: tencent-hy-1.0`) |
| Formato de pesos | `safetensors` (archivo `dfly21.safetensors`, esquema `dfly21`, SHA256 `bfaec8fba702858be0ab79366f4b5f64c1540b4c952572b0b762bb8c9138af8b`) |

Otros datos del repositorio: tamaño de 1,3 GB, creado el 25 de diciembre de 2026 y actualizado el 26 de diciembre de 2026, con 0 descargas y 0 *likes* en el momento de la consulta.

## Arquitectura y entrenamiento

El modelo es un borrador especulativo `DFly2.1` afinado para emparejarse con `tencent/Hy4.1-flash-INT4`. El entrenamiento se estructuró en dos etapas con *entropy snapping* (`KL + TV(p_0.95)`) y calibración posterior de la cabeza de confianza, sobre 11.989 secuencias limpias multidominio sin solapamiento con los conjuntos de evaluación. El borrador se integra sin cambios de CLI y con el valor por defecto `--drafter-cut 0.05`, y la verificación especulativa garantiza la equivalencia matemática del resultado (pérdida nula), de modo que la mejora de calidad afecta a la tasa de aceptación y a la latencia, no a la distribución del modelo principal.

La innovación destacada por el autor es la calibración de la cabeza de confianza: reduce el error Brier de 0,2818 a 0,1670 (−40,7 %), lo que rebaja las propuestas desperdiciadas (`proposed / accepted`) de 6,94 / 3,22 a 4,04 / 3,21 con `cut=0.05` (−41,8 %). El borrador también gana en 7 de 7 posiciones de borrado en modo greedy y en 6 de 7 en modo chat, y mantiene la latencia del propio borrador en 9,25 ms en RTX 4090 (frente a 9,23 ms del `DFly2.1` de serie). Los mayores incrementos por dominio reportados son Tool Calling (+0,22 tok/paso a T=1.0), Chat (+0,25 tok/paso a T=0.0) y Code con *tree search* `ZE-8` (+13–15 % sobre borrado lineal).

## Capacidades

- Generación de tokens candidatos para verificación especulativa sobre `tencent/Hy4.1-flash-1.5-flash-INT4` (modelo principal), sin cambiar la distribución de salida del modelo principal.
- Borrado de secuencias en dominios concretos: código, matemáticas, *tool calling* y *chat*.
- Estimación de confianza por paso para detención temprana (cabeza de confianza calibrada, usada por `--drafter-cut`).
- Compatibilidad con *tree search* `ZE-8` además del borrado lineal.
- Integración directa con B-Line v1.5.7 (`--drafter 1 --drafter-model`) sin flags adicionales ni variables de entorno.
- No se documentan capacidades de visión, audio, razonamiento autónomo, agentes ni multilingüismo propias del borrador; dependen del modelo principal.
- No es un modelo de instrucciones: no se le deben enviar *prompts* de usuario de forma directa.

## Casos de uso

- Servicio de chat de alta concurrencia sobre Intel Arc Pro B70: usar el borrador para elevar el rendimiento de 40,6 tok/s (decodificación simple) a 73,7 tok/s de media y 117,5 tok/s de pico con una sola B70 de 32 GB, manteniendo la salida equivalente a la del modelo principal.
- Despliegue de *tool calling* en producción: el dominio de herramientas es donde el autor reporta el mayor aumento en 4× B70 con INT4-Main (+21,5 % a T=1.0), útil en asistentes que emiten llamadas estructuradas a funciones.
- Generación de código asistida en IDE: con búsqueda en árbol `ZE-8` se reporta +13–15 % sobre borrado lineal en el dominio de código, lo que reduce el tiempo hasta primer token completo en autocompletado.
- Razonamiento matemático interactivo: ganancia reportada de +12,8 % en vivo en el pack INT4-Main a T=1.0, adecuada para cuadernos de cálculo donde la latencia percibida importa.
- Inferencia con presupuesto de VRAM muy ajustado: el borrador ocupa 0,45 GiB, lo que permite desplegarlo junto al modelo principal en un único acelerador de 32 GB con contexto de 135.168 tokens.
- Evaluación de modelos de borrado (investigación): el paquete incluye suites de 800 bloques no vistos (400 a T=0.0 y 400 a T=1.0) y comparativas `R / DBlaze V3 / R2` sobre 40 *prompts* (4× B70) y 20 *prompts* (1× B70) como referencia reproducible de tasa de aceptación.
- Escalado a multi-GPU: de 73,7 tok/s en 1× B70 a 130,0 tok/s en 2× B70 y 161,6 tok/s en 4× B70 en la configuración `2xB60-48GB-IQ2XXS-Mix`.

## Benchmarks y rendimiento

Comparativa directa del propio borrador en RTX 4090, sobre 800 bloques no vistos (400 a T=0.0 y 400 a T=1.0, 0 fallos):

| Metrica (suite no vista, 800 bloques) | DFly2.1 de serie | DBlaze-FT-Hy4.1-Flash V3 | Variacion |
|---|---|---|---|
| Aceptacion greedy (T=0.0) | 3,65 tok/paso | 3,79 tok/paso | +4,0 % (7/7 posiciones) |
| Aceptacion chat (T=1.0) | 3,22 tok/paso | 3,29 tok/paso | +2,3 % (6/7 posiciones) |
| Error de confianza (Brier) | 0,2818 | 0,1670 | −40,7 % |
| Propuestas / aceptadas (cut=0.05) | 6,94 / 3,22 | 4,04 / 3,21 | −41,8 % desperdicio |
| Latencia del borrador (RTX 4090) | 9,23 ms | 9,25 ms | Practicamente identica |

Rendimiento en B-Line v1.5.7 con `2xB60-48GB-IQ2XXS-Mix` (FAULT_DELTA = 0):

| Hardware | Pack | Sin borrador (TG) | DBlaze V3 (media / pico) | Notas |
|---|---|---|---|---|
| 1× Arc Pro B70 (32 GB) | 2xB60-48GB-IQ2XXS-Mix | 40,6 tok/s | 73,7 (T=1.0) / 117,5 pico | 2,89× pico, 1,82× media; 16T escritorio 55,5 / 92,8 |
| 2× Arc Pro B70 (64 GB) | 2xB60-48GB-IQ2XXS-Mix | 71,5 tok/s | 130,0 / 190,6 pico | VRAM pura, 2.144 PP |
| 4× Arc Pro B70 (128 GB) | 2xB60-48GB-IQ2XXS-Mix | 95,6 tok/s | 161,6 / 228,9 pico | VRAM pura, 2.700 PP |
| 4× Arc Pro B70 (128 GB) | INT4-Main (lossless) | 102,0 tok/s | 139,0 (T=1.0) / 237,0 pico | KL = 0,00000; C=8 331,2 tok/s |

Barrido en vivo `Stock R / DBlaze V3 / Stock R2` con `--lookup 0 --copy-lookup 0` y `--drafter-cut 0.05` (40 *prompts* en 4× B70, 20 en 1× B70):

| Configuracion | Temp | Serie R / R2 | DBlaze V3 media (mediana / pico) | Ganancia en vivo |
|---|---|---|---|---|
| 4× B70, INT4-Main lineal | T=1.0 | 119,4 / 125,8 tok/s | 139,0 (138,1 / 211,8) | +13,4 % (Tool +21,5 %, Code +12,8 %, Math 167,7) |
| 4× B70, INT4-Main lineal | T=0.0 | 124,6 / 128,8 tok/s | 140,9 (147,3 / 237,0) | +11,3 % |
| 4× B70, INT4-Main ZE-8 | T=1.0 | 125,7 / 123,1 tok/s | 133,4 (133,8 / 206,6) | +7,2 % |
| 4× B70, INT4-Main ZE-8 | T=0.0 | 126,2 / 124,0 tok/s | 130,2 (134,7 / 181,6) | +4,0 % |
| 1× B70, 46 GB IQ2_XXS lineal | T=1.0 | 41,6 / 42,1 tok/s | 45,3 (46,8 / 68,7) | +8,4 % |
| 1× B70, 46 GB IQ2_XXS lineal | T=0.0 | 41,9 / 41,9 tok/s | 46,7 (47,5 / 67,7) | +11,5 % |
| 1× B70, 46 GB IQ2_XXS ZE-8 | T=1.0 | 41,2 / 42,3 tok/s | 44,7 (46,1 / 62,6) | +7,0 % |
| 1× B70, 46 GB IQ2_XXS ZE-8 | T=0.0 | 41,4 / 42,1 tok/s | 45,9 (47,3 / 65,2) | +10,0 % |

No hay resultados de benchmarks académicos (MMLU, HumanEval, GSM8K) en la información disponible: las métricas son tasas de aceptación y rendimiento de decodificación especulativa. Verificación de integridad reportada: 4/4 `SHA256SUMS` coincidentes.

## Requisitos de hardware

- VRAM del borrador: 0,45 GiB con el kernel `DFly2.1` de B-Line v1.5.7; el repo pesa 1,3 GB en disco.
- Aceleradores medidos: Intel Arc Pro B70 (32 GB), en configuraciones de 1, 2 y 4 tarjetas; también Intel Arc B60 referenciadas en los packs (`2xB60-48GB-IQ2XXS-Mix`). En RTX 4090 se midió únicamente la latencia del borrador (9,25 ms) en el arnés de PyTorch.
- La VRAM total necesaria depende del modelo principal `tencent/Hy4.1-flash-INT4`, no del borrador: los packs IQ2_XXS se sitúan en torno a 46 GB y el pack INT4-Main requiere el entorno de 128 GB para 4× B70.
- No cabe en GPU de consumo: con 32 GB por tarjeta el modelo principal ya exige cuantización agresiva; el borrador por sí solo sí cabría, pero no tiene utilidad sin el modelo principal.
- Opciones de despliegue: `B-Line v1.5.7` (compilado `build/bline-server`) con `--drafter 1 --drafter-model <carpeta>`; argumentos de referencia `--tp 1 --kv int4-swa8 --context 135168 --prefill-chunk 4096 --graphs 1` para 1× B70. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Rendimiento y latencia: 117,5 tok/s de pico en 1× B70 (73,7 de media no vista), 190,6 tok/s de pico en 2× B70, 237,0 tok/s de pico en 4× B70 con INT4-Main; throughput de prefill de 2.144 PP (2× B70) y 2.700 PP (4× B70); 331,2 tok/s con concurrencia C=8 en 4× B70. Se reporta aproximadamente el 98 % del techo de ancho de banda DRAM de la Arc Pro B70.

## Comparativa con modelos similares

| Modelo | Rol | Tamano / parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| DBlaze-FT-Hy4.1-Flash V3 | Drafter especulativo afinado | No disponible (artefacto de 1,3 GB) | No disponible | 3,79 tok/paso greedy; 117,5 tok/s pico en 1× B70 | `tencent-hy-1.0` | Hugging Face, repo de `nxtlvltech` |
| DFly2.1 de serie | Drafter especulativo base | No disponible | No disponible | 3,65 tok/paso greedy; Brier 0,2818 | Segun el proyecto que lo distribuye (no disponible) | Referenciado como base de la comparativa |
| `tencent/Hy4.1-flash-INT4` | Modelo principal verificado | No disponible | 135.168 tokens (segun configuracion de ejemplo) | 40,6 tok/s sin borrador en 1× B70 | `tencent-hy-1.0` | Hugging Face, `tencent` |

No se dispone de datos de otros borradores especulativos comparables (por ejemplo de familias Llama o Qwen) en la información proporcionada.

## Limitaciones y advertencias

- Es un borrador, no un modelo de usuario: enviarle *prompts* directamente no produce respuestas útiles.
- Ligado a un *runtime* concreto: los datos de rendimiento están medidos con B-Line v1.5.7 y los *packs* de `nxtlvltech/Tencent-Hy4.1-Flash-B-Line`; no hay evidencia de funcionamiento fuera de ese ecosistema.
- Todas las cifras proceden del propio autor y de sus arneses de evaluación (800 bloques no vistos, 40 y 20 *prompts*); no hay replicaciones independientes.
- Licencia `tencent-hy-1.0` (campo `license: other`): las condiciones concretas de uso comercial, redistribución y atribución no están detalladas en la información disponible y deben consultarse en el archivo `LICENSE` del repositorio y en las condiciones del modelo base de Tencent.
- Idiomas soportados no declarados: el comportamiento lingüístico depende íntegramente del modelo principal.
- Al ser la verificación especulativa sin pérdida, el borrador no puede empeorar la calidad de la salida, pero un uso incorrecto (por ejemplo, variar `--drafter-cut` o desalinear el esquema `dfly21.safetensors`) sí puede degradar la tasa de aceptación y, con ella, la latencia.
- Repositorio con 0 descargas y 0 *likes* en el momento de la consulta y creado dos días antes de esta ficha: madurez y soporte comunitario sin verificar.
- Los resultados de 117,5 tok/s en una B70 dependen de la cuantización IQ2_XXS y de los archivos `Engram-FP8`; no son extrapolables a otros *packs* ni a otras GPU.

## Enlaces

- Hugging Face del modelo: https://huggingface.co/nxtlvltech/DBlaze-FT-Hy4.1-Flash
- Modelo base: https://huggingface.co/tencent/Hy4.1-flash-INT4
- Repositorio de packs: https://huggingface.co/nxtlvltech/Tencent-Hy4.1-Flash-B-Line
- Notas de la version B-Line v1.5.7: https://github.com/nxtlvlyt/b-line/releases/tag/v1.5.7
