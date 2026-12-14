# reezex00001/Qwen4-35B-A3B-MTP-KO-v2-GGUF

## Resumen

Qwen4-35B-A3B MTP KO-v2 es un cabezal borrador (*draft head*) de decodificacion especulativa por prediccion multi-token (MTP, *Multi-Token Prediction*) en formato GGUF, publicado por el usuario reezex00001. No es un modelo generativo completo, sino un componente auxiliar de 1 capa (`nextn_predict_layers=1`) disenado para acelerar la inferencia del modelo base Qwen/Qwen4-35B-A3B y de sus derivados GGUF cuantizados. Su funcion es proponer tokens candidatos que el modelo objetivo verifica, de modo que la calidad final de la salida no cambia.

El borrador se ha destilado y ajustado con aproximadamente 115 millones de tokens, con enfasis en coreano, sobre la distribucion del modelo base combinado con el LoRA LPFchan/Qwen4-35B-A3B-Multilingual-Fix-LoRA. Emplea el formato estandar `qwen4exp` de llama.cpp (32 tensores) y se carga directamente con `--spec-type draft-mtp`, por lo que funciona en los backends CUDA, Metal, ROCm y Vulkan sin conversiones adicionales.

Su relevancia practica es la aceleracion medible: en pruebas del autor sobre una RX 7900 XTX con ROCm y `n=2`, alcanza una tasa de aceptacion mediana del 61,2% en un panel de seis dominios (coreano, codigo, agente en ingles, generacion de codigo y JSON con herramientas), con picos del 87,1% en generacion de codigo, lo que se traduce en un incremento del 23,4% en velocidad de decodificacion sobre un derivado sin censura del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Cabezal borrador MTP de 1 capa (`nextn_predict_layers=1`) sobre transformer MoE Qwen4-35B-A3B; formato llama.cpp `qwen4exp` |
| Parametros totales | no disponible (el modelo base se denomina 35B-A3B; el recuento del borrador no se especifica) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible para el borrador (las pruebas se hicieron con ventana KV de 256K en el modelo objetivo y 32K en el derivado) |
| Tipos de cuantizacion | Q4_K (cuerpo) + Q6_K (cabeza de salida); Q4_K (cuerpo) + Q4_0 (tablas) |
| Idiomas soportados | Coreano (ko), ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (32 tensores, esquema `qwen4exp`) |

## Arquitectura y entrenamiento

El artefacto es un cabezal de prediccion multi-token de una sola capa que se acopla al modelo objetivo durante la decodificacion especulativa. En cada paso propone hasta `n=2` tokens candidatos; el modelo objetivo los verifica en lote y solo acepta aquellos que coinciden con su propia distribucion, de modo que el proceso es matematicamente sin perdida en cuanto a calidad de salida. El contenedor GGUF usa el esquema estandar de llama.cpp con 32 tensores, lo que garantiza compatibilidad directa con el motor sin formatos propietarios.

El entrenamiento consistio en destilacion y ajuste fino sobre unos 115 millones de tokens, ejecutados en una RTX 5080, alineando el borrador con la distribucion de Qwen4-35B-A3B cuando se le aplica el LoRA multilingue de LPFchan. El autor indica que el borrador mantiene tasas de aceptacion altas tanto sobre el modelo original en varias cuantizaciones (IQ3_S, IQ4_XS, Q4_K_M, Q8_0) como sobre derivados sin censura (OpenUncensored-24G). La cabecera GGUF hereda metadatos del esquema base, incluido `general.quantized_by: Unsloth`, aunque los pesos del borrador son propios y se publican bajo Apache-2.0.

## Capacidades

- Aceleracion de decodificacion especulativa para Qwen4-35B-A3B y derivados GGUF mediante MTP con `n=2`.
- Propuesta de tokens en coreano, ingles, codigo y JSON estructurado, con tasas de aceptacion medidas en esos dominios.
- Compatibilidad con llama.cpp en CUDA, Metal, ROCm y Vulkan a traves de `--spec-type draft-mtp`.
- Funcionamiento con o sin el LoRA multilingue recomendado (el LoRA mejora el ajuste de distribucion en coreano).
- Verificacion sin perdida: la salida final conserva la distribucion del modelo objetivo.
- No genera texto por si mismo; requiere un modelo objetivo y un motor llama.cpp compatible con MTP.

## Casos de uso

- Servicio de chat en coreano de baja latencia: acoplar el borrador a un Qwen4-35B-A3B cuantizado en IQ4_XS o Q4_K_M para reducir el tiempo por token en respuestas conversacionales, aprovechando la aceptacion del 44-58% medida en dominios `ko-tech` y `ko-summary`.
- Asistente de programacion en produccion: en tareas de generacion de codigo la aceptacion alcanza el 87,1%, por lo que el borrador aporta la mayor ganancia en autocompletado y sintesis de funciones dentro de IDE o pipelines de CI/CD.
- Agentes con llamadas a herramientas: el dominio `json-tool` muestra un 65,2% de aceptacion, adecuado para flujos que emiten JSON estructurado y requieren muchos tokens de salida cortos y predecibles.
- Despliegue en GPU de consumo con VRAM ajustada: la variante Q4_K + Q4_0 ocupa 1,07 GB y ahorra unos 125 MiB frente a la variante Q6_K, util en tarjetas de 24 GB donde el modelo objetivo y el contexto compiten por memoria.
- Sustitucion de motores propietarios en inference serving: integracion en llama-server con `--model-draft` y `--spec-draft-n-max 2` para obtener ganancias de throughput sin cambiar el modelo de referencia.
- Evaluacion comparativa de tecnicas de aceleracion: usar el panel de seis dominios del autor como referencia para medir el impacto de MTP frente a decodificacion especulativa clasica en distintos backends.
- Escenarios multilingues coreano-ingles: el par de idiomas soportado cubre atencion al cliente y resumen documental bilingue donde el modelo base ya se usa con el LoRA de LPFchan.

## Benchmarks y rendimiento

Datos publicados por el autor. Entorno: AMD RX 7900 XTX 24 GB, ROCm, `n=2`, LoRA LPFchan aplicado, panel fijo de seis dominios.

Modelo base vanilla Qwen4-35B-A3B (GSQ-RCO IQ3_S, KV 256K) con borrador `ko-v2` Q4_K-Q6_K-out:

| Dominio | Decodificacion (tok/s) | Tasa de aceptacion | Aceptados / propuestos |
|---|---:|---:|---:|
| ko-tech | 89,56 | 44,1% | 179 / 406 |
| ko-code | 97,43 | 55,7% | 201 / 361 |
| ko-summary | 102,70 | 58,4% | 206 / 353 |
| en-agent | 109,70 | 64,0% | 215 / 336 |
| json-tool | 102,51 | 65,2% | 60 / 92 |
| code-gen | 125,94 | 87,1% | 243 / 279 |
| Mediana | 102,48 | 61,2% | — |

Derivado sin censura OpenUncensored-24G (Q4_K MoE, 32K, misma configuracion A/B):

| Condicion | Decodificacion mediana | Tiempo total mediano | Aceptacion mediana | Nota |
|---|---:|---:|---:|---|
| Sin MTP (baseline) | 88,03 tok/s | 4,62 s | — | Mismo motor y ajustes |
| MTP `ko-v2` (`n=2`) | 108,65 tok/s (+23,4%) | 3,81 s (-17,5%) | 62,0% | Ventaja en los seis dominios; `code-gen` 124,75 tok/s con 83,3% |

No se han publicado resultados de benchmarks academicos (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM del borrador: 1,20 GB (variante Q4_K + Q6_K) o 1,07 GB (variante Q4_K + Q4_0), adicionales a la memoria del modelo objetivo y de la cache KV.
- GPU recomendadas: el autor valido en RX 7900 XTX 24 GB (ROCm) y entreno en RTX 5080; el backend CUDA cubre A100, H100 y RTX 4090, y el formato es compatible con Metal y Vulkan.
- GPU de consumo: cabe en tarjetas de 24 GB junto a un modelo objetivo cuantizado en IQ3_S o IQ4_XS; en 16 GB la viabilidad depende de la cuantizacion del modelo objetivo y del contexto.
- Despliegue: llama.cpp y llama-server con `--spec-type draft-mtp`, `--model-draft`, `--spec-draft-n-max 2`, `--spec-draft-p-min 0.0` y `--spec-draft-n-ubatch 64`. No se mencionan vLLM, TGI ni Ollama para este artefacto.
- Latencia y throughput: mediana de 102,48 tok/s en el modelo vanilla y 108,65 tok/s en el derivado sin censura; la mejora depende de la eficiencia del lote de verificacion `n=2` de cada backend, con especial sensibilidad a las optimizaciones de kernel para RDNA3 en ROCm.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B MTP KO-v2 | Cabezal borrador MTP GGUF | no disponible | no disponible | Apache-2.0 | Hugging Face (repo de 2,3 GB) |
| Qwen/Qwen4-35B-A3B | Modelo base MoE | 35B totales, A3B activos (segun denominacion) | no disponible | Apache-2.0 | Hugging Face |
| LPFchan/Qwen4-35B-A3B-Multilingual-Fix-LoRA | LoRA complementario | no disponible | no disponible | no disponible | Hugging Face |
| OpenUncensored-24G | Derivado sin censura de Qwen4-35B-A3B | no disponible | 32K (en pruebas) | no disponible | Hugging Face |

No se dispone de datos de otros cabezales borrador MTP comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Es un artefacto auxiliar, no un modelo autonomo: sin un modelo objetivo Qwen4-35B-A3B y un llama.cpp con soporte `draft-mtp` no produce salida.
- El ajuste esta sesgado hacia coreano e ingles; el rendimiento en otros idiomas no esta medido y probablemente sea inferior.
- La tasa de aceptacion depende del dominio: cae al 44,1% en `ko-tech` frente al 87,1% en `code-gen`, de modo que la ganancia de velocidad varia segun la carga.
- Las cifras de rendimiento proceden de un unico entorno (RX 7900 XTX, ROCm) y pueden no reproducirse en CUDA, Metal o Vulkan.
- El borrador es no oficial y no esta avalado por el equipo de Qwen; la cabecera GGUF hereda metadatos del esquema base (`general.quantized_by: Unsloth`) que no reflejan la autoria real de los pesos.
- El LoRA recomendado se descarga por separado y su licencia no se detalla en la informacion disponible; verificar antes de uso comercial.
- Al ser decodificacion especulativa verificada, no introduce alucinaciones adicionales, pero hereda integramente los sesgos y riesgos del modelo objetivo.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validacion independiente de la comunidad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/reezex00001/Qwen4-35B-A3B-MTP-KO-v2-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- LoRA recomendado: https://huggingface.co/LPFchan/Qwen4-35B-A3B-Multilingual-Fix-LoRA
