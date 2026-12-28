# Plus-Ten/NemoChonk-Flash-422B-A24B-Preview-FITQ2-3.5bpw-drafter

## Resumen

NemoChonk-Flash-422B-A24B-Preview-FITQ2-3.5bpw-drafter es un sidecar de 0,98 GB publicado por Plus-Ten que acelera la decodificacion especulativa del modelo cuantizado Mia-AiLab/NemoChonk-Flash-422B-A24B-Preview-FITQ2-3.5bpw. No es un modelo autonomo: contiene las diez capas lineales del drafter MTP (multi-token prediction) y una copia de la head de salida, ambas re-codificadas en NVFP4, para que cada paso de borrador lea menos bytes que con la capa MTP en BF16 y la head en 6 bits del pack original.

El sidecar se situa junto a los ficheros del pack de 182,5 GB sin modificarlos y solo cambia la velocidad de inferencia, nunca la salida: los tokens propuestos por el drafter son verificados por el modelo objetivo. El motor de referencia, PlusTen-AI/Mistral-5-Flash-TP2 sobre dos DGX Spark, reporta tasas de aceptacion de borradores del 63 % en codigo, 53 % en JSON y 48 % en prosa con un agente, y del 61 %, 61 % y 52 % con cuatro agentes concurrentes.

Por su naturaleza auxiliar, su relevancia es practica para despliegues del modelo base de 422B parametros totales y 24B activos, donde reducir el coste por paso de decodificacion especulativa se traduce directamente en throughput. La licencia es la Mistral 5 Ecosystem Open-Weight License, heredada del checkpoint original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Sidecar de decodificacion especulativa: capa MTP (drafter) con lineales NVFP4 y head de salida duplicada; el modelo objetivo es un transformer MoE |
| Parametros totales | 0,98 GB de pesos en el sidecar (no se indica numero de parametros); el modelo base declara 422B totales |
| Parametros activos | 24B en el modelo base; no disponible para el sidecar |
| Longitud de contexto | No disponible en el sidecar; el modelo base no especifica valor concreto en la informacion proporcionada |
| Tipos de cuantizacion | NVFP4 (W4A16, activaciones BF16, acumulacion FP32); formatos modelopt: U8 para pesos, F8_E4M3 para weight_scale, F32 para weight_scale_2 |
| Idiomas soportados | No disponibles |
| Licencia | Mistral 5 Ecosystem Open-Weight License (license: other) |
| Formato de pesos | safetensors (model-drafter-nvfp4.safetensors) mas manifiesto drafter.json |

## Arquitectura y entrenamiento

El sidecar no es un modelo entrenado sino una re-codificacion exacta en NVFP4 de la capa MTP del checkpoint original mistralai/NemoChonk-Flash-422B-A24B-Preview y de su head de salida. Incluye diez lineales en BF16 convertidas a NVFP4: mtp_linear, las proyecciones de atencion wq, wk, wv y wo, el indexador wq_b, las proyecciones latentes down y up del MoE, y w1 y w2 del experto compartido, ademas de output_draft, copia de la head. Cada tensor se redondea al valor NVFP4 mas cercano con escala global amax/2688 (wk y wv comparten escala), con un error relativo de 0,083 a 0,095 por tensor. Los expertos enrutados MXFP4, las normas y el embedding de la capa MTP permanecen en el pack original.

La generacion del sidecar se realizo con el script tools/drafter_nvfp4.py del motor Mistral-5-Flash-TP2 en aproximadamente 15 segundos, partiendo del pack y de la head del checkpoint original. El motor ejecuta estas lineales como pesos NVFP4 sobre activaciones BF16 (W4A16) con sumas FP32 y usa output_draft en lugar de la head del modelo objetivo durante el borrador. No hay informacion sobre datos de entrenamiento, RLHF o DPO en la documentacion disponible, ya que el sidecar no implica entrenamiento adicional.

## Capacidades

- Decodificacion especulativa con drafter MTP: propone hasta seis borradores por ronda que el modelo objetivo verifica.
- Reduccion de bytes leidos por paso de borrador (NVFP4 frente a BF16 y head de 6 bits del pack).
- Compatibilidad con el motor Mistral-5-Flash-TP2 en configuracion de dos DGX Spark.
- Integracion automatica mediante ./start.sh download con commit fijado y verificacion sha256.
- Funcionamiento como componente opcional: sin el sidecar, el motor usa la capa MTP del pack y la head del modelo objetivo.
- No dispone de capacidades propias de generacion, razonamiento, tool calling o multilingues; estas corresponden al modelo base.

## Casos de uso

- Servido de codigo asistido en produccion: el sidecar eleva la tasa de aceptacion de borradores al 63 % con un agente, lo que reduce el numero de verificaciones por token generado en tareas de autocompletado y generacion de codigo.
- Generacion de JSON estructurado para APIs: la tasa de aceptacion del 61 % en cargas concurrentes (cuatro agentes) lo hace adecuado para pipelines que producen salidas JSON validas a alta frecuencia.
- Despliegue en hardware limitado: en dos DGX Spark, el sidecar de 0,98 GB permite mantener la decodificacion especulativa activa sin aumentar la huella del pack de 182,5 GB.
- Inferencia multiusuario concurrente: con cuatro agentes simultaneos las tasas de aceptacion se mantienen (61 % en codigo y JSON, 52 % en prosa), lo que sostiene el throughput en servidores compartidos.
- Redaccion de texto largo: con respuestas de 2.048 tokens tras un contexto de 8K, la aceptacion del 48-52 % en prosa acelera la generacion de documentos sin alterar el contenido final.
- Reproducibilidad de despliegues: el motor descarga el sidecar con commit y sha256 fijados, lo que facilita despliegues auditables en entornos de investigacion.
- Evaluacion comparativa de decodificacion especulativa: permite medir el impacto de cuantizar el drafter a NVFP4 frente a la capa MTP BF16 original en condiciones controladas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La unica metrica reportada es la tasa de aceptacion de borradores con el motor Mistral-5-Flash-TP2 1.0.0 en dos DGX Spark (ajustes de servido por defecto, effort max, hasta 6 borradores por ronda, respuestas de 2.048 tokens tras 8K de contexto):

| Escenario | 1 agente | 4 agentes simultaneos |
|---|---:|---:|
| Codigo | 63 % | 61 % |
| JSON | 53 % | 61 % |
| Prosa | 48 % | 52 % |

## Requisitos de hardware

- VRAM adicional del sidecar: 0,98 GB (fichero model-drafter-nvfp4.safetensors) sumados al pack base de 182,5 GB.
- GPU de referencia: dos NVIDIA DGX Spark con el motor Mistral-5-Flash-TP2; no se especifican otras configuraciones.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: motor Mistral-5-Flash-TP2 (descarga mediante ./start.sh download o hf download); no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no se reportan valores absolutos; solo las tasas de aceptacion de borradores de la tabla anterior.

## Comparativa con modelos similares

No disponible. No se han identificado en la informacion proporcionada sidecars comparables de decodificacion especulativa cuantizados para modelos MoE de este tamano.

## Limitaciones y advertencias

- No es un modelo autonomo: requiere el pack Mia-AiLab/NemoChonk-Flash-422B-A24B-Preview-FITQ2-3.5bpw y el motor Mistral-5-Flash-TP2 para funcionar.
- Solo modifica la velocidad: los borradores son verificados por el modelo objetivo, por lo que no corrige ni agrava errores de generacion del modelo base.
- El redondeo a NVFP4 introduce un error relativo de 0,083-0,095 por tensor en las lineales del drafter, lo que puede reducir ligeramente la tasa de aceptacion frente a la capa MTP en BF16.
- Sesgos y riesgo de alucinacion: no disponibles para el sidecar; heredados del modelo base Mistral.
- Idiomas soportados: no disponibles.
- Restricciones de uso comercial: sujeto a la Mistral 5 Ecosystem Open-Weight License; debe revisarse el texto de LICENSE.md antes de un uso comercial.
- La informacion sobre benchmarks de calidad, contexto e idiomas del modelo base no esta recogida en la documentacion disponible.

## Enlaces

- Hugging Face: https://huggingface.co/Plus-Ten/NemoChonk-Flash-422B-A24B-Preview-FITQ2-3.5bpw-drafter
- Modelo base cuantizado: https://huggingface.co/Mia-AiLab/NemoChonk-Flash-422B-A24B-Preview-FITQ2-3.5bpw
- Checkpoint original: https://huggingface.co/mistralai/NemoChonk-Flash-422B-A24B-Preview
- Motor de inferencia: https://github.com/PlusTen-AI/Mistral-5-Flash-TP2
