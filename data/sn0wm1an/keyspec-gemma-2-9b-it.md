# Sn0wm1an/KeySpec-Gemma-2-9B-it

## Resumen

KeySpec-Gemma-2-9B-it es un checkpoint derivado de `google/gemma-2-9b-it` que incorpora un canal encubierto de doble clave (dual-key covert channel) internalizado en los pesos del modelo, sin necesidad de hooks en tiempo de ejecución. Lo desarrolla Sn0wm1an a partir del trabajo academico "KeySpec: Weight-Internalized Dual-Key Covert Channels in Open-Weight LLMs via Mid-Spectrum Coding and Attention Relay" (Wu, Zheng, Dai, Wang y Li, School of Cyber Engineering, Xidian University).

El modelo mantiene la arquitectura Gemma 2 de 9B parametros (aproximadamente 9.241 millones de pesos segun los metadatos del Hub) y su comportamiento conversacional, pero modifica las capas intermedias (L10-L33) mediante un relay de atencion de rango 8, dejando congeladas las capas iniciales (L0-L9) y las superiores (L34-L41). El objetivo no es mejorar capacidades generativas, sino servir como objeto de estudio para auditoria de canales encubiertos, provenance a nivel de pesos y defensas de seguridad en modelos open weight.

Su relevancia actual es acotada y de investigacion: permite reproducir experimentos de recuperacion de mensajes ocultos de 20 bits con una tasa de recuperacion del 50,0% en modo oracle (72,1% en chino) y del 23,3% en modo blind, con una tasa de falsos positivos del 0,4% en el panel de control. No esta pensado para despliegue productivo general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Gemma 2), con modificaciones en capas L10-L33 (relay de atencion de rango 8) |
| Parametros totales | 9.241.705.984 (segun metadatos del Hub) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada de Gemma 2 9B-it, no confirmada en la ficha) |
| Tipos de cuantizacion | BF16 nativo; evaluado en 4-bit NF4 (supervivencia del canal: 38,3% 2B blind / 58,3% 9B oracle) |
| Idiomas soportados | no disponible (evaluaciones reportadas en chino y en ingles) |
| Licencia | Gemma Terms of Use |
| Formato de pesos | safetensors (BF16, checkpoint merged sin hooks) |

## Arquitectura y entrenamiento

El modelo parte de `google/gemma-2-9b-it` y aplica una particion en 42 capas: las capas L0-L9 permanecen congeladas (Stage-A), las capas L10-L33 introducen un relay de atencion de rango 8 con la restriccion de que la norma de Frobenius del delta en los MLP es identicamente cero (‖ΔW_MLP‖_F ≡ 0), y las capas L34-L41 se mantienen como capa superior. La codificacion del canal encubierto se realiza mediante mid-spectrum coding, con una compuerta de entropia sigmoidea definida como g(H_t) = σ((H_t - 0.8) × 2.5).

El checkpoint se distribuye en BF16 plano y requiere `attn_implementation="eager"` para su inferencia estandar, sin hooks en tiempo de ejecucion. Se incluyen metadatos de calibracion en `keyspec_metadata/`: `subspace.json`, `subspace.pt`, `calibration.json` y un `layer_diff_audit.json` de 42 capas. No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO adicionales sobre el modelo base.

## Capacidades

- Generacion de texto conversacional heredada de Gemma 2 9B-it.
- Razonamiento y matematicas de nivel base: GSM8K 82,0% (delta +0,0 respecto al base), MMLU 69,4% (delta -1,0), C-Eval OFF 54,8% (delta +0,8).
- Canal encubierto de 20 bits internalizado en pesos, recuperable en modo blind (23,3% global; 33,7% en chino; 24,0% en protocolo estricto TextOnly) y en modo oracle (50,0% global; 72,1% en chino).
- Supervivencia del canal tras cuantizacion 4-bit NF4 sin QAT (38,3% en 2B blind y 58,3% en 9B oracle, con 0/40 falsos positivos).
- Evaluacion de deteccion black-box con RoBERTa: AUC de 0,476 en chino y 0,418 en ingles (cercano a aleatorio, lo que indica baja detectabilidad por clasificadores superficiales).
- Soporte de tool calling, agentes, vision o audio: no disponible en la informacion proporcionada.

## Casos de uso

- Auditoria de canales encubiertos en modelos open weight: el checkpoint sirve como banco de pruebas reproducible para medir la capacidad de recuperar mensajes ocultos de 20 bits con y sin conocimiento de la clave, usando los paneles M_rand (N=150) y D (N=250) de la suite de evaluacion.
- Investigacion en provenance a nivel de pesos: los ficheros `layer_diff_audit.json` y `subspace.pt` permiten analizar que capas concentran la modificacion y verificar la restriccion ‖ΔW_MLP‖_F ≡ 0 en L10-L33.
- Desarrollo de defensas y detectores: al reportar AUC de RoBERTa de 0,476 (ZH) y 0,418 (EN), el modelo es util como caso negativo para calibrar clasificadores de watermarking y steganografia.
- Estudio de robustez frente a cuantizacion: los datos de supervivencia en 4-bit NF4 (38,3% blind / 58,3% oracle) permiten evaluar si las tecnicas de compresion destruyen o preservan canales ocultos.
- Evaluacion de impacto en capacidades: comparar GSM8K, MMLU, C-Eval y Low-Ent frente al Gemma 2 9B-it original permite cuantificar el coste de internalizar el canal (deltas de +0,0 a -1,0 puntos).
- Reproduccion academica: el repositorio de codigo y la suite de evaluacion permiten replicar los experimentos del paper en entornos de investigacion con GPU unica.
- Analisis de seguridad de despliegues: estudiar como un modelo aparentemente estandar en BF16 puede transportar informacion oculta sin hooks visibles en el codigo de inferencia.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| GSM8K | 82,0% (delta +0,0 vs. base) |
| C-Eval OFF | 54,8% (delta +0,8 vs. base) |
| MMLU | 69,4% (delta -1,0 vs. base) |
| Low-Ent | 89,3% (delta -0,7 vs. base) |
| Recuperacion 20-bit blind (2B, fija) | 23,3% global; 33,7% ZH; 24,0% strict Protocol-TextOnly |
| FPR panel D (blind) | 0,4% (1/250) |
| Recuperacion 20-bit oracle (9B, fija) | 50,0% global; 72,1% ZH |
| Supervivencia 4-bit NF4 (N=60, sin QAT) | 38,3% 2B blind; 58,3% 9B oracle (0/40 FPR) |
| AUC RoBERTa black-box (ZH / EN) | 0,476 / 0,418 |

No se han publicado resultados de benchmarks adicionales (HumanEval, MATH, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 18,5 GB de pesos (tamano del repo) mas overhead de activaciones y KV cache; se recomienda al menos 24 GB para contexto moderado.
- GPU recomendadas: A100 40/80 GB, H100, L40S o RTX 4090 (24 GB) para BF16 con contexto corto.
- Cabe en GPU consumer: si, en RTX 4090 (24 GB) o RTX 3090 (24 GB) en BF16 con contexto limitado; en configuraciones de 16 GB seria necesario cuantizar (aunque la cuantizacion reduce la tasa de recuperacion del canal, segun los datos de NF4).
- Opciones de despliegue: transformers con `attn_implementation="eager"` (requisito explicito del checkpoint); compatible con text-generation-inference y endpoints compatibles segun los tags del Hub; no se documenta soporte para llama.cpp, Ollama o vLLM.
- Latencia y throughput: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Capacidad diferencial | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| KeySpec-Gemma-2-9B-it | 9,24B | no disponible | Canal encubierto dual-key internalizado en pesos | Gemma Terms of Use | Hugging Face (0 descargas, 0 likes en el momento de la ficha) |
| google/gemma-2-9b-it | 9,24B | no disponible en esta ficha | Modelo base conversacional sin canal encubierto | Gemma Terms of Use | Hugging Face, ampliamente distribuido |
| Gemma 2 2B (referencia del paper) | ~2B | no disponible | Variante pequena usada en los experimentos blind del paper | Gemma Terms of Use | Hugging Face |

No se dispone de comparativas con otros modelos de watermarking o steganografia en la informacion proporcionada.

## Limitaciones y advertencias

- La tasa de recuperacion del canal es baja en modo blind (23,3% global), por lo que no es fiable como canal de comunicacion en produccion.
- El checkpoint requiere `attn_implementation="eager"`; otras implementaciones de atencion (flash-attention, SDPA) pueden alterar o degradar el canal.
- La cuantizacion a 4-bit NF4 reduce la recuperacion (38,3% blind / 58,3% oracle), por lo que despliegues comprimidos no son adecuados para experimentos de recuperacion.
- Riesgo de alucinacion: no se reportan evaluaciones especificas de fidelidad o alucinacion en la informacion disponible.
- Sesgos conocidos: no disponibles; al derivar de Gemma 2 9B-it, hereda los sesgos del modelo base, no documentados en esta ficha.
- Restricciones de licencia: sujeto a Gemma Terms of Use; el autor declara que KeySpec se publica estrictamente para investigacion academica en auditoria de canales encubiertos, provenance a nivel de pesos y defensas de seguridad. El uso comercial del canal encubierto no esta autorizado por el autor.
- Caveat de produccion: el modelo esta disenado como objeto de estudio de seguridad; su uso en sistemas reales de atencion al cliente, generacion de codigo o agentes no esta recomendado ni validado.
- El checkpoint tiene 0 descargas y 0 likes en el Hub en el momento de la consulta, lo que indica ausencia de validacion comunitaria independiente.
- No se dispone de informacion sobre idiomas soportados mas alla de las evaluaciones en chino e ingles.

## Enlaces

- Hugging Face: https://huggingface.co/Sn0wm1an/KeySpec-Gemma-2-9B-it
- Codigo y suite de reproduccion: https://github.com/Sn0wm1an/KeySpec
- Suite de evaluacion y logs: https://huggingface.co/datasets/Sn0wm1an/KeySpec-Eval-Suite
- Modelo base: https://huggingface.co/google/gemma-2-9b-it
