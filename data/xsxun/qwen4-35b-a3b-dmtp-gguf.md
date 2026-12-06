# xsxun/Qwen4-35B-A3B-DMTP-gguf

## Resumen

Qwen4-35B-A3B-DMTP-gguf es una conversión a formato GGUF del checkpoint draft DMTP (Dynamic Multi-Token Prediction) para el modelo base Qwen/Qwen4-35B-A3B. No se trata de un modelo generativo completo, sino de un componente auxiliar de decodificación especulativa diseñado para acelerar la inferencia del modelo objetivo en llama.cpp. Lo publica el usuario xsxun en Hugging Face y deriva del checkpoint original Piggy12/Qwen4-35B-A3B-dmtp, con licencia Apache-2.0 heredada.

El draft implementa la técnica DMTP descrita en el paper arXiv:2611.37561: ejecuta el MTP nativo del modelo objetivo para proponer el primer token T1 y, a continuación, un draft paralelo de estilo DFlash2 condicionado por el último token emitido, T1 y la representación predictiva del MTP, que genera un bloque completo de 8 posiciones `[A, T1, MASK x6]` por cada ronda de verificación. El resultado es un incremento medible de la longitud media aceptada por paso.

Con 358.857.216 parámetros (359M), un tamaño de repositorio de 1,1 GB y solo dos ficheros GGUF (F16 y Q8_0), este draft es relevante para quienes despliegan Qwen4-35B-A3B en llama.cpp y buscan reducir latencia sin reentrenar el modelo objetivo. Requiere una build de llama.cpp con el driver `draft-dmtp`, que aún no está en upstream.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Draft especulativo DMTP (MTP nativo + DFlash2 paralelo) sobre transformer Qwen4-35B-A3B |
| Parámetros totales | 358.857.216 (359M) |
| Parámetros activos | no disponible (el draft no es MoE; el modelo objetivo sí lo es) |
| Longitud de contexto | no disponible (depende del modelo objetivo; ejemplo de servidor con `-c 32768`) |
| Tipos de cuantización | F16 y Q8_0 (Q8_0 probado; otras cuantizaciones no validadas) |
| Idiomas soportados | en, zh |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (con metadatos y tensores extendidos `dflash`) |

## Arquitectura y entrenamiento

El draft DMTP no es un transformer independiente en el sentido habitual, sino un cabezal especulativo acoplado al bloque MTP nativo del modelo objetivo (`blk.40.nextn.*`, con `nextn_predict_layers=1`). En cada ronda de verificación, el MTP nativo propone el primer token T1; después, un draft paralelo de estilo DFlash2, condicionado por el último token emitido, T1 y la representación predictiva del MTP, rellena las seis posiciones restantes del bloque de 8 slots `[A, T1, MASK x6]`. El draft reutiliza el tokenizador, los embeddings y la cabeza de salida del modelo objetivo, lo que explica su reducido tamaño (359M).

Los GGUF emplean metadatos y tensores extendidos `dflash`: hyper-connections, attention output gate, MTP T1 residual, máscaras consecutivas y feature taps post-HC-mix. El checkpoint se entrenó con datos VL y de contexto largo según la model card, aunque la validación publicada es solo de texto. No se detalla el número de tokens de entrenamiento ni la composición exacta del dataset, ni si hubo RLHF o DPO; esa información no está disponible.

## Capacidades

- Decodificación especulativa: propone bloques de hasta 8 tokens por ronda de verificación (1 MTP + 6 propuestas DFlash + token ancla).
- Aceleración de inferencia en llama.cpp mediante el driver `draft-dmtp`.
- Compatibilidad con el modelo objetivo Qwen4-35B-A3B siempre que conserve el bloque MTP nativo.
- Soporte de tokenizador, embeddings y cabeza de salida heredados del modelo objetivo.
- Idiomas: inglés y chino (según tags del modelo).
- No es un modelo conversacional autónomo: no genera respuestas por sí mismo, solo borradores para verificación.
- Capacidades multimodales: el checkpoint se entrenó con datos VL, pero el serving multimodal no está probado.
- Tool calling y agentes: no aplica directamente al draft; depende del modelo objetivo.

## Casos de uso

- Aceleración de servidores llama.cpp en producción: desplegar `llama-server` con `-md Qwen4-35B-A3B-dmtp-Q8_0.gguf` y `--spec-type draft-dmtp --spec-draft-n-max 7` para reducir latencia en generaciones estructuradas, donde la aceptación alcanza 0,85-0,88.
- Generación de código y JSON estructurado: en salidas repetitivas o con formato fijo la aceptación media llega a ~7,0 tokens por paso, lo que reduce el número de verificaciones y el coste por token generado.
- Razonamiento matemático en producción: con prompts de estilo matemático la aceptación media es de 4,6 tokens, útil en pipelines de resolución de problemas con Qwen4-35B-A3B.
- Evaluación comparativa de drafts: usar el F16 como referencia y el Q8_0 para producción, ya que ambos rinden igual en los benchmarks publicados (5,05 de longitud media aceptada).
- Investigación en decodificación especulativa: reproducir el esquema DMTP frente a DFlash2 (4,38) y MTP nativo solo (2,94) sobre el mismo target IQ3_S.
- Despliegue en hardware con memoria limitada: el draft Q8_0 ocupa 375 MB, lo que permite añadirlo a configuraciones donde el modelo objetivo ya consume la mayor parte de la VRAM.
- Chat abierto de baja latencia: aunque la aceptación baja a 0,23-0,36 (longitud media 2,6-3,5), sigue aportando cierta aceleración en conversación multi-turno.

## Benchmarks y rendimiento

Validación sobre target Qwen4-35B-A3B IQ3_S en GB10, prompt matemático greedy:

| Configuración | Longitud media aceptada |
|---|---|
| DMTP (F16 o Q8_0) | 5,05 |
| DFlash2 sidecar | 4,38 |
| MTP nativo solo | 2,94 |

Aceptación por posición (DMTP, prompt matemático greedy): 0,949 / 0,846 / 0,718 / 0,538 / 0,410 / 0,308 / 0,282.

Tráfico de servidor con `--spec-draft-n-max 7`:

| Tipo de tráfico | Aceptación | Longitud media |
|---|---|---|
| Generaciones largas repetitivas/estructuradas | 0,85-0,88 | ~7,0 |
| Chat abierto | 0,23-0,36 | 2,6-3,5 |
| Estilo matemático | no disponible | 4,6 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM del draft: 696 MB en F16, 375 MB en Q8_0, adicional a la del modelo objetivo.
- VRAM total: depende del target Qwen4-35B-A3B y su cuantización (el ejemplo de validación usa IQ3_S).
- GPU recomendadas: GB10 (validado); cualquier GPU capaz de ejecutar el target en llama.cpp con `-ngl 99 -ngld 99`.
- Consumer GPU: el draft Q8_0 cabe en cualquier GPU con ~400 MB libres, pero el target de 35B condiciona el conjunto.
- Despliegue: exclusivamente llama.cpp con build que incluya el driver `draft-dmtp` (no está en upstream). `llama-cli` y `llama-server` soportados.
- Latencia y throughput: no se publican cifras absolutas de tokens por segundo; solo métricas de aceptación.

## Comparativa con modelos similares

| Modelo | Parámetros | Tipo | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-DMTP-gguf | 359M | Draft especulativo DMTP | no disponible | Apache-2.0 | GGUF, llama.cpp con driver `draft-dmtp` |
| DFlash2 sidecar | no disponible | Draft especulativo DFlash2 | no disponible | no disponible | Referenciado como baseline (4,38 aceptación) |
| MTP nativo de Qwen4-35B-A3B | integrado en target | MTP nativo | no disponible | Apache-2.0 (heredada) | Incluido en el modelo objetivo |

No se dispone de datos suficientes para comparar con drafts especulativos de otros ecosistemas (EAGLE, Medusa) en la información proporcionada.

## Limitaciones y advertencias

- Requiere una build de llama.cpp con el driver `draft-dmtp`; las builds upstream no lo ejecutan.
- Solo se ha validado con texto; el serving multimodal está sin probar pese al entrenamiento con datos VL.
- El Q8_0 está probado y equipara al F16, pero otras cuantizaciones no están validadas.
- La calidad del draft depende del bloque MTP nativo del target; con targets cuantizados, los logits MTP T1 arrastran ruido de cuantización.
- No es un modelo autónomo: no responde prompts por sí mismo, solo propone tokens para verificación.
- Idiomas limitados a inglés y chino según los tags; no se documenta cobertura adicional.
- Riesgo de alucinación: no aplica al draft en sí, sino al target; el draft no filtra contenido.
- Sesgos: no documentados en la model card.
- Uso comercial: permitido por Apache-2.0, pero conviene verificar la licencia del checkpoint original Piggy12/Qwen4-35B-A3B-dmtp y del modelo base.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; no hay validación comunitaria independiente.

## Enlaces

- Hugging Face: https://huggingface.co/xsxun/Qwen4-35B-A3B-DMTP-gguf
- Checkpoint original del draft: https://huggingface.co/Piggy12/Qwen4-35B-A3B-dmtp
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Paper DMTP: https://arxiv.org/abs/2611.37561
