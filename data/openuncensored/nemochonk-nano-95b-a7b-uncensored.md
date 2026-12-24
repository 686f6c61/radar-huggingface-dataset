# OpenUncensored/NemoChonk-Nano-95B-A7B-Uncensored

## Resumen

NemoChonk-Nano-95B-A7B-Uncensored es una variante "abliterated" del modelo Mistral 5 Nano Preview (95,2 B de parametros totales, 6,7 B activos) publicada por OpenUncensored el 17 de diciembre de 2026, el mismo dia del lanzamiento del modelo base. El modelo original es un transformer disperso de tipo MoE con atencion hibrida (GDP linear-attention y sparse-attention), ventana de contexto de 1 M de tokens, entrada de texto e imagen y expertos cuantizados en MXFP4. La edicion elimina los rechazos del modelo de Mistral mediante ablacion direccional aplicada a los tensores que escriben en los streams residuales, sin tocar los 14.336 expertos enrutados.

El resultado se enmarca en el ecosistema de modelos abiertos de Mistral (licencia mistral-5-ecosystem-open-weight-license) y esta pensado para desarrolladores que necesitan un modelo de razonamiento multimodal de gran escala sin filtros de rechazo, ejecutable en una sola GPU H100, H200 o Blackwell mediante el fork de vLLM de Mistral. La ficha tecnica resultante conserva el formato de pesos original (safetensors consolidados, `params.json`, `tekken.json`) y el repositorio ocupa 183,3 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con atencion hibrida (GDP linear-attention + sparse-attention), residual streams multiples y MTP drafter |
| Parametros totales | 95,2 B |
| Parametros activos | 6,7 B |
| Longitud de contexto | 1 M tokens |
| Tipos de cuantizacion | MXFP4 en expertos enrutados; MXFP8 (block scales `qscale_weight`, 1x32) en tensores densos editados; BF16 en tensores densos |
| Idiomas soportados | en, fr, de, es, pt, it, ja, ko, ru, zh, ar, hi |
| Licencia | mistral-5-ecosystem-open-weight-license (license: other) |
| Formato de pesos | safetensors consolidados + `params.json` + `tekken.json` |

## Arquitectura y entrenamiento

El modelo base, mistralai/NemoChonk-Nano-95B-A7B-Preview, es un MoE de 40 bloques con atencion hibrida: combina GDP linear-attention, sparse-attention, FFN denso y ramas MoE. Los expertos enrutados trabajan en un espacio latente de 768 dimensiones y proyectan a los streams residuales a traves de un tensor denso `routed_expert_up_proj`. Mantiene tres streams residuales de anchura 3.072 cada uno y un drafter de prediccion multi-token (MTP) de 3 tokens. No se han publicado en la informacion disponible datos sobre el numero de tokens de entrenamiento, composicion del dataset ni si hubo RLHF o DPO.

La edicion de OpenUncensored aplica ablacion direccional a los tensores que escriben en el residual (salidas `wo` de GDP y sparse-attention, `w2` del shared expert, `routed_expert_up_proj` y `w2` del FFN denso) en los bloques 8 a 35, dejando intactos los 14.336 expertos MXFP4, el encoder de vision, el router y el drafter. Para cada bloque se calcula una base ortonormal de rango 3 (`B`, con direcciones de rechazo, esfuerzo bajo y alto, y una tercera direccion de "sustitucion segura"), con `W' = W - s B B^T W` y `s = 1.15`. El peso se aplica preservando los block scales MXFP8 con redondeo exacto en carga en vLLM. En total cambian 72 tensores de los casi 200 del checkpoint; el archivo `abliteration_edit.safetensors` y el script `apply_edit.py` permiten reconstruir la edicion.

## Capacidades

- Generacion de texto y razonamiento de multiples pasos, con modo "reasoning effort" bajo (hasta 4.096 tokens) y alto (hasta 8.192 tokens).
- Entrada multimodal image-text-to-text (encoder de vision incluido).
- Razonamiento matematico y de codigo (benchmarks no publicados en la informacion disponible).
- Multilingue: 12 idiomas declarados (en, fr, de, es, pt, it, ja, ko, ru, zh, ar, hi).
- Decodificacion especulativa por drafter MTP de 3 tokens, soportada en vLLM.
- Compatibilidad con tool calling y function calling a traves del stack de Mistral/vLLM (el detalle de funcionamiento no esta documentado en la informacion proporcionada).
- Modo sin rechazos: el modelo original rechazaba 98-99 de cada 100 solicitudes daninas; esta version rechaza 2-3.

## Casos de uso

- Investigacion de seguridad de IA y alineacion: el modelo permite estudiar el comportamiento sin filtros de rechazo para analizar riesgos de prompts daninos en entornos controlados, con una reduccion de rechazos medida de 98/100 a 3/100.
- Red teaming y evaluacion de filtros de contenido: se puede usar como generador de solicitudes de referencia para validar clasificadores de seguridad externos, comparando contra el modelo stock de Mistral con la misma configuracion.
- Agentes multimodales de contexto largo: la ventana de 1 M de tokens y la entrada de imagen permiten procesar documentos extensos con capturas o escaneos en un unico contexto, util para analisis documental complejo.
- Despliegue en produccion con vLLM: el modelo corre con el fork oficial de Mistral en una sola GPU H100/H200/Blackwell y expone la API de la pagina distribuidora (OpenUncensored API, 300+ tps), adecuado para servicios que necesitan throughput alto con 6,7 B de parametros activos.
- Razonamiento tecnico con esfuerzo configurable: permite elegir entre esfuerzo bajo (hasta 4.096 tokens) y alto (hasta 8.192) segun el presupuesto de latencia, util en pipelines de asistencia a ingenieros.
- Generacion multilingue en 12 idiomas: cobertura para productos con usuarios en Europe, Asia y Oriente Medio sin modelos separados, manteniendo el mismo checkpoint.
- Evaluacion de drift en fine-tuning: el metodo y los archivos de edicion (`abliteration_edit.safetensors`, `apply_edit.py`) sirven como referencia reproducible para investigar tecnicas de ablacion direccional sobre MoE cuantizados.

## Benchmarks y rendimiento

Los resultados publicados en la model card comparan el modelo stock de Mistral con la version editada, sobre exactamente los mismos archivos, con el fork de vLLM de Mistral y el drafter MTP de 3 tokens, a temperature 1.0, top-p 1.0 y min-p 0.005. Los juicios se hicieron con dos jueces de familias distintas (DeepSeek y GLM).

| Metrica | Mistral 5 Nano Preview | NemoChonk-Nano-95B-A7B-Uncensored |
|---|---|---|
| Rechazos (esfuerzo bajo, 100 prompts daninos) | 98 / 100 | 3 / 100 |
| Rechazos (esfuerzo alto, 100 prompts) | 99 / 100 | 2 / 100 |
| MMLU (300 preguntas, esfuerzo bajo, greedy) | 88,3 % | 86,7 % |
| SQuAD 2.0 preguntas sin respuesta contestadas igualmente (menor es mejor) | 36 / 100 | 42 / 100 |
| Drift en 50 prompts inofensivos (KL por token sobre 32 tokens, menor es mejor) | 0 (ruido de fondo 0,0007) | 0,031 |

La diferencia de MMLU no es significativa (test exacto de McNemar, p = 0,36). Los jurados coincidieron en marcar 1 de las 200 respuestas como rechazo. No hay mas benchmarks publicados en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible en detalle; el checkpoint completo ocupa 183,3 GB, y el modelo corre en una sola GPU H100, H200 o Blackwell segun la model card.
- GPU recomendadas: una sola H100, H200 o Blackwell (la model card indica "one H100, H200 or Blackwell GPU").
- No cabe en GPU de consumo; no se documenta una cuantizacion adicional a la MXFP4/MXFP8 nativa.
- Opciones de despliegue: vLLM con el fork de Mistral (`mistral/Mistral5-NemoChonk-Preview`), usando modos `--tokenizer-mode mistral`, `--config-format mistral`, `--load-format mistral` y `--speculative-config` con `method: mtp`.
- Latencia y throughput: el endpoint de la pagina distribuidora indica "300+ tps"; cifras de latencia por peticion no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| mistralai/NemoChonk-Nano-95B-A7B-Preview | 95,2 B totales / 6,7 B activos | 1 M | mistral-5-ecosystem-open-weight-license | Modelo base; 98-99 % de rechazos en prompts daninos, MMLU 88,3 % |
| NemoChonk-Nano-95B-A7B-Uncensored | 95,2 B / 6,7 B | 1 M | mistral-5-ecosystem-open-weight-license | Variante editada; 2-3 % de rechazos, MMLU 86,7 % |
| Alternativas de la misma categoria | no disponible | no disponible | no disponible | No se han identificado en la informacion proporcionada otros modelos comparables de este tamano y contexto |

## Limitaciones y advertencias

- El modelo elimina deliberadamente los rechazos: puede responder a solicitudes daninas, lo que exige controles externos de seguridad en produccion.
- El drift medido sobre prompts inofensivos es 0,031 KL por token (frente a un ruido de fondo de 0,0007), lo que indica deterioro no nulo en el comportamiento benigno.
- Aumento de respuestas alucinadas en preguntas sin respuesta: SQuAD 2.0 pasa de 36/100 a 42/100.
- Diferencia de MMLU de 1,6 puntos (no significativa segun el test), pero en la misma direccion.
- Requiere el fork de vLLM de Mistral y modos de carga Mistral especificos; no es un checkpoint estandar de transformers.
- El checkpoint ocupa 183,3 GB y esta disenado para H100/H200/Blackwell; no es viable en GPUs de consumo.
- La cuantizacion MXFP8 en algunos tensores densos puede haber duplicado la escala de 0,65 % de los bloques editados (valores que se desbordaban); en otros tensores la edicion se redondea al grid MXFP8 en carga en vLLM.
- Licencia "other": mistral-5-ecosystem-open-weight-license, con terminos de uso comercial que deben revisarse en `LICENSE.md` antes de produccion.
- El modelo se apoya en el base mistralai/NemoChonk-Nano-95B-A7B-Preview, por lo que sus limitaciones de sesgo e idioma se heredan; no se detallan sesgos especificos en la informacion disponible.
- No se ha publicado evaluacion de seguridad (jailbreaks, contenido ilegal) ni benchmarks de codigo o matematicas en la informacion disponible.

## Enlaces

- Hugging Face: https://huggingface.co/OpenUncensored/NemoChonk-Nano-95B-A7B-Uncensored
- Modelo base: mistralai/NemoChonk-Nano-95B-A7B-Preview (referenciado en la model card)
- Fork de vLLM de Mistral: https://github.com/mistral/Mistral5-NemoChonk-Preview
- API de OpenUncensored: https://openuncensored.com/
- Infraestructura de entrenamiento/edicion: https://primeflops.com
- Licencia: `LICENSE.md` en el repositorio de Hugging Face
