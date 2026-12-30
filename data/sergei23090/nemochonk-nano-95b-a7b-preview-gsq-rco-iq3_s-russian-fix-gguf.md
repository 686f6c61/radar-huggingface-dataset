# sergei23090/NemoChonk-Nano-95B-A7B-Preview-GSQ-RCO-IQ3_S-Russian-Fix-GGUF

## Resumen

NemoChonk Nano 95B A7B Preview GSQ-RCO IQ3_S Russian Fix GGUF es una cuantización GGUF en formato IQ3_S del modelo Mistral 5 Nano Preview (familia NemoChonk), de arquitectura MoE con 95.192.439.439 parámetros totales y unos 7B activos por token. El repositorio lo publica el usuario sergei23090 y toma como origen el cuantizado GSQ-RCO de ISTA-DASLab, que a su vez deriva del modelo base `mistralai/NemoChonk-Nano-95B-A7B-Preview`.

Su rasgo diferencial es que incorpora un adaptador LoRA rank-1 ("Russian-Fix v1") fusionado únicamente en el tensor de salida (`output.weight`, en Q4_K). El adaptador reduce la fuga de palabras inglesas, caracteres de otras escrituras y mezclas cirílico-latino en respuestas en ruso, sin tocar el código, los términos técnicos, las fórmulas LaTeX ni las respuestas en inglés.

Es relevante porque permite desplegar un MoE de 95B con ventana de contexto de hasta 1.048.576 tokens en llama.cpp con una huella de 37,22 GiB, y porque el parche corrige un defecto lingüístico concreto observado en el modelo base (entre el 5,7 % y el 13,7 % de respuestas rusas con contaminación de escritura según la model card) reduciéndolo a menos del 1 %.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | MoE (Mixture of Experts), arquitectura declarada `nemochonk` en GGUF v3 |
| Parámetros totales | 95.192.439.439 |
| Parámetros activos | ~7B por token (A7B) |
| Longitud de contexto | hasta 1.048.576 tokens |
| Tipos de cuantización | IQ3_S (cuantización del cuerpo), `output.weight` en Q4_K |
| Idiomas soportados | ruso (ru), inglés (en) |
| Licencia | mistral-5-ecosystem-open-weight-license (etiquetada como `other`) |
| Formato de pesos | GGUF v3 (un único archivo, 39.965.122.144 bytes / 37,22 GiB) |

Datos adicionales del archivo: nombre `NemoChonk-Nano-95B-A7B-Preview-GSQ-RCO-IQ3_S-ru-fix.gguf`, SHA-256 `25c2424198edb2b7322c0721c2c46ac25eeb9826dcaf621b965f0f7be384d593`. Librería declarada: llama.cpp. Pipeline: text-generation. Tamaño del repositorio en el Hub: 40,0 GB.

## Arquitectura y entrenamiento

El modelo es un transformer disperso de tipo MoE: 95.192.439.439 parámetros totales con aproximadamente 7B activos por token, lo que sitúa el coste de inferencia en el orden de un modelo denso de ~7B pese al tamaño del checkpoint. La arquitectura interna declarada en el GGUF es `nemochonk`, una variante de la familia Mistral 5 Nano Preview. La model card no aporta detalle sobre número de capas, dimensión oculta, número de expertos, tokens de entrenamiento, composición del dataset ni si hubo fases de RLHF o DPO: esos datos no están disponibles en la información proporcionada.

La modificación respecto al cuantizado original es mínima y verificable: solo se reemplaza el tensor `output.weight`, fusionando un adaptador LoRA rank-1 entrenado para suprimir la contaminación de escritura en ruso. El autor indica que el tamaño de archivo y la tabla de tensores coinciden con el original y que no se alteraron ni los demás tensores ni la cabecera GGUF. La comprobación realizada es estructural; no consta un pase completo de inferencia sobre esta build GGUF concreta. El modelo base admite etiquetas think (modo de razonamiento) y dispone de artefactos MTP y vision separados que no se incluyen en este repositorio.

## Capacidades

- Generación de texto conversacional en ruso e inglés, con etiquetas think para razonamiento explícito (en las pruebas del adaptador se registraron 72 respuestas con reasoning).
- Razonamiento de múltiples pasos y modo thinking, según la model card y las pruebas efectuadas con el adaptador.
- Generación y preservación de código: los bloques de código, los identificadores y las fórmulas matemáticas LaTeX se mantienen intactos pese al parche lingüístico.
- Preservación de terminología técnica y siglas en latino (`API`, `CPU`, `GPU`, `CUDA`, `Python`, `HTML`, `JSON`, `Transformers`, `llama.cpp`, `vLLM`, `NVIDIA`) dentro de respuestas en ruso.
- Contexto largo de hasta 1.048.576 tokens, útil para documentos extensos y conversaciones de muchos turnos.
- Compatibilidad con `llama-server` de llama.cpp y con la plantilla de chat Jinja (`--jinja`).
- Capacidad multimodal opcional: requiere un `mmproj` externo de la familia del modelo base, no incluido en el repositorio.
- Capacidad de predicción multi-token (MTP) disponible en el ecosistema del modelo base mediante archivos aparte, no incluidos aquí.
- Tool calling y uso como agente: no confirmado explícitamente para esta cuantización en la información disponible; el control "tools" del benchmark del autor pasa 12/12, aunque en el contexto de una prueba de conservación de texto.

## Casos de uso

- Atención al cliente en ruso: el modelo gestiona conversaciones multi-turno con contexto de hasta 1.048.576 tokens y, gracias al parche Russian-Fix, evita insertar palabras en inglés o caracteres de otras escrituras en las respuestas, un defecto que en la versión original afectaba al 5,7 %-13,7 % de los textos rusos generados.
- Generación de documentación técnica bilingüe ruso-inglés: el adaptador está diseñado para conservar siglas y términos en latino dentro de explicaciones en ruso, por lo que resulta adecuado para manuales, notas de versión y documentación de API sin romper los identificadores.
- Asistente de programación en entornos mixtos: al preservar íntegros los bloques de código y las fórmulas LaTeX mientras el texto explicativo permanece en ruso, encaja en pipelines de revisión de código y explicación de errores para equipos rusohablantes.
- Procesamiento de documentos extensos: con una ventana declarada de hasta 1.048.576 tokens puede resumir o extraer información de contratos, informes y expedientes largos sin troceado agresivo, aunque el coste de memoria KV crece con el contexto configurado.
- Despliegue local en llama.cpp: el formato GGUF y el tamaño de 37,22 GiB permiten servirlo con `llama-server -m ... --jinja` en estaciones de trabajo con GPU de gama alta o en servidores multiusuario.
- Evaluación y ajuste de modelos para rusohablantes: el repositorio sirve como referencia reproducible de un parche lingüístico aplicado solo a la cabeza de salida, con métricas antes/después documentadas, útil para investigar mitigación de contaminación de escritura.
- Generación de contenido creativo y textos de trabajo en ruso: las pruebas del adaptador cubren 1.536 respuestas de texto libre en tres grupos (textos de trabajo, textos cotidianos y creativos, explicaciones con terminología) con reducción de fugas del 8,8 % al 0,6 %.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. Los únicos datos numéricos aportados por el autor son pruebas de contaminación lingüística con el adaptador v1 (no son benchmarks de conocimiento ni de capacidad de razonamiento):

| Prueba | Respuestas | Original | Russian-Fix |
|---|---:|---:|---:|
| Textos de trabajo (fuga de escritura) | 512 | 29 (5,7 %) | 4 (0,8 %) |
| Textos cotidianos y creativos | 512 | 36 (7,0 %) | 3 (0,6 %) |
| Explicaciones con términos técnicos | 512 | 70 (13,7 %) | 2 (0,4 %) |
| Total | 1.536 | 135 (8,8 %) | 9 (0,6 %) |

Pruebas adicionales declaradas por el autor:

| Prueba | Resultado |
|---|---|
| `langleak-bench 0.6.0` (`--tier full --langs ru`), 36 respuestas rusas y 36 controles, sobre pack MXFP4 | 0/36 script-level o broken (IC 95 %: 0,0-9,7 %); 0/36 con foreign words; 0/36 en thread rule |
| Controles code / language / names / tools | 6/6, 12/12, 6/6, 12/12 |
| Respuestas cortadas por límite de tokens | 0 |
| Protocolo completo de 2.304 respuestas (otra build de Mistral 5 Nano Preview con adaptador v1) | 6 activaciones mecánicas y 3 reales tras revisión manual; ejemplos de fuga real: `Пре헤дер`, `rила`, `nовления/ổnовления` |
| Verificación estructural de la GGUF publicada | Tamaño de archivo y tabla de tensores iguales al original; solo cambia la cabeza de salida. No se realizó pase completo de inferencia |

Nota: las pruebas con `langleak-bench` y las manuales corresponden a builds `.basalt` con el mismo adaptador v1 (IQ3_S con contexto de 65.536 y vision desactivada), no a esta GGUF, que solo fue comprobada estructuralmente. El servidor se identificó como `basalt 0.11.0` en modo `llama`, con muestreo `temperature 0.7, top_p 0.8, top_k 20, min_p 0`. Solo se probó el ruso; los otros 14 idiomas no se evaluaron.

## Requisitos de hardware

- Tamaño del archivo GGUF: 39.965.122.144 bytes (37,22 GiB). La memoria requerida es, como mínimo, ese tamaño más la caché KV y el overhead de llama.cpp; con contexto máximo de 1.048.576 tokens la caché KV, especialmente en un modelo MoE de 95B parámetros totales, puede superar los 37 GiB y exige técnicas de compresión (quantized KV, `--kv-unified`, offload parcial) si no se dispone de memoria abundante.
- GPU de 48 GiB o más (A6000, L40S, A100 80GB, H100 80GB, RTX 6000 Ada con cuantized KV) permiten cargar el modelo completo en VRAM.
- En GPU de consumo: no cabe en tarjetas de 24 GiB (RTX 4090, 3090) sin offload parcial a CPU; con `-ngl` parcial el rendimiento cae de forma acusada. Con dos o más GPU de 24 GiB o una workstation con 64-128 GB de RAM y offload parcial es viable en modo interactivo.
- Despliegue: llama.cpp es el entorno de referencia (`llama-server -m NemoChonk-Nano-95B-A7B-Preview-GSQ-RCO-IQ3_S-ru-fix.gguf --jinja`, añadiendo `-c` para el contexto deseado). vLLM y TGI no tienen soporte confirmado para la arquitectura `nemochonk` en esta información; Ollama podría consumir el GGUF si su versión de llama.cpp soporta la arquitectura.
- Latencia y throughput: no disponible. Requiere medir en el hardware objetivo; no se han publicado cifras de tokens por segundo ni latencia de primer token.
- Para modo multimodal se necesita un `mmproj` compatible de la familia del modelo base, fuera del repositorio.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Formato | Notas |
|---|---|---|---|---|---|---|
| NemoChonk Nano 95B A7B Preview GSQ-RCO IQ3_S Russian Fix (este) | 95.192.439.439 totales, ~7B activos | hasta 1.048.576 tokens | ru, en | mistral-5-ecosystem-open-weight-license | GGUF IQ3_S, `output.weight` en Q4_K | Adaptador Russian-Fix fusionado en la cabeza de salida |
| NemoChonk-Nano-95B-A7B-Preview-GSQ-RCO-GGUF (ISTA-DASLab) | 95.192.439.439 totales, ~7B activos | hasta 1.048.576 tokens | no especificado en la información | derivada del modelo base | GGUF IQ3_S | Cuantizado de referencia sin parche lingüístico; contaminación de escritura en ruso del 5,7 %-13,7 % |
| `mistralai/NemoChonk-Nano-95B-A7B-Preview` (modelo base) | 95.192.439.439 totales, ~7B activos | hasta 1.048.576 tokens | no especificado en la información | mistral-5-ecosystem-open-weight-license | safetensors no confirmado / no disponible | Presenta fugas de palabras inglesas y escrituras extranjeras en textos rusos |
| `sergei23090/NemoChonk-Nano-95B-A7B-Preview-Russian-Fix-LoRA` | adaptador LoRA rank-1 | n/a | ru, en | no especificada en la información | adaptador LoRA | Útil para aplicar el parche sobre otras cuantizaciones del modelo base |

No se dispone de datos de otros modelos de referencia fuera del ecosistema Mistral 5 Nano en la información proporcionada, por lo que no se ofrecen comparativas de rendimiento con alternativas de terceros.

## Limitaciones y advertencias

- La GGUF publicada solo se verificó estructuralmente: tamaño de archivo y tabla de tensores coinciden con el original y solo cambia la cabeza de salida. No consta un pase completo de generación sobre esta build; el autor lo indica de forma explícita.
- Las métricas de calidad lingüística provienen de builds `.basalt` y de packs MXFP4/MXFP4 con el mismo adaptador v1, no de esta IQ3_S. Existe una probabilidad de que la cuantización IQ3_S introduzca regresiones adicionales.
- La cuantización IQ3_S reduce la ventana de contexto y la calidad respecto al BF16; las pruebas manuales se hicieron con 65.536 tokens y vision desactivada. El contexto máximo de 1.048.576 tokens no está verificado en esta build.
- El adaptador se entrenó y evaluó solo para el ruso (36 respuestas + 36 controles en `langleak-bench`, 1.536 respuestas en el protocolo de texto libre). Los otros 14 idiomas del modelo base no se probaron y pueden comportarse de forma distinta.
- A pesar del parche persisten fugas reales: en el protocolo de 2.304 respuestas quedaron 3 casos reales tras revisión manual, con ejemplos como `Пре헤дер`, `rила` y `nовления/ổnовления`. No es una garantía de ausencia total de caracteres extraños.
- La licencia es `mistral-5-ecosystem-open-weight-license`, marcada como `other` en el Hub: es necesario revisar el archivo `LICENSE.md` para conocer las condiciones exactas de uso comercial, redistribución y obligaciones de atribución antes de emplear el modelo en producción.
- La arquitectura `nemochonk` puede no estar soportada por todos los runners; llama.cpp es el entorno de referencia. vLLM, TGI y Ollama no tienen soporte confirmado en esta información.
- No se incluyen en el repositorio ni los archivos MTP ni el `mmproj` de visión, por lo que las capacidades multimodales o de decodificación multi-token no se pueden activar solo con este archivo.
- Riesgo de alucinación: no se han publicado evaluaciones de veracidad o factualidad; el modelo no dispone de god-ratio ni benchmarks de conocimiento en la información disponible.
- Sesgos: no se han documentado sesgos específicos del modelo ni del adaptador; la evaluación del adaptador se centró exclusivamente en la orto-grafía de las respuestas en ruso.
- El repositorio tiene 1.052 descargas y 0 likes en el momento de la consulta, y fue creado el 27 de diciembre de 2026: la validación por parte de la comunidad es muy limitada.

## Enlaces

- Repositorio GGUF en Hugging Face: https://huggingface.co/sergei23090/NemoChonk-Nano-95B-A7B-Preview-GSQ-RCO-IQ3_S-Russian-Fix-GGUF
- Cuantizado de origen (ISTA-DASLab): https://huggingface.co/ISTA-DASLab/NemoChonk-Nano-95B-A7B-Preview-GSQ-RCO-GGUF
- Adaptador LoRA Russian-Fix: https://huggingface.co/sergei23090/NemoChonk-Nano-95B-A7B-Preview-Russian-Fix-LoRA
- Checkpoint BF16 con Russian-Fix: https://huggingface.co/sergei23090/NemoChonk-Nano-95B-A7B-Preview-russian-fix
- Modelo base (Mistral): https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
