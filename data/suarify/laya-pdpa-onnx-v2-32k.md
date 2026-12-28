# Suarify/laya-pdpa-onnx-v2-32k

## Resumen

`Suarify/laya-pdpa-onnx-v2-32k` es la exportacion a ONNX de `Suarify/laya-pdpa-my-v2`, un clasificador de cumplimiento de la PDPA (Personal Data Protection Act) de Malasia disenado para transcripciones de llamadas. El modelo no es un clasificador de secuencia convencional: evalua diez preguntas tipadas por llamada (ocho clases si/no, una severidad ordenada y una eleccion de quien realizo la divulgacion) mediante slots `[MASK]` insertados en una secuencia construida ad hoc. Lo publica el usuario Suarify con licencia Apache 2.0 y un tamano de repositorio de 1,7 GB.

La exportacion se realizo con `torch.onnx.export(dynamo=True)`, opset 18 y datos externos, e incorpora una innovacion relevante: el vocabulario base de 256.000 tokens se poda a 32.000, recortando la tabla de embeddings de 256.000 a 32.000 filas y reduciendo los parametros de 322M a 150M. El conjunto de tokens conservado es consciente del sistema de escritura (se preservan todos los tokens CJK y tamil de un solo caracter, mas byte fallback), de modo que el modelo mantiene cobertura para sus cuatro idiomas declarados: malayo, ingles, chino y tamil.

El autor marca explicitamente este build como **superseded** y recomienda `Suarify/laya-pdpa-onnx-v3-32k`. La razon es grave: el split de test con el que se midieron las cifras contenia cero filas positivas para `pdpa_mykad`, `pdpa_bank_card` y `pdpa_credential_otp`, por lo que cualquier exactitud reportada para esas tres clases equivale a la tasa de acertar respondiendo siempre "no". Se mantiene publico por reproducibilidad, no para uso en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder de tipo mmBERT (base `Suarify/laya-pdpa-my-v2`), exportado a ONNX con clasificacion por slots `[MASK]` |
| Parametros totales | 150M (tras podar el vocabulario de 256.000 a 32.000 tokens; el base tenia 322M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 32.000 tokens (segun el sufijo `32k` del identificador; no se detalla en la model card) |
| Tipos de cuantizacion | fp32 (`onnx/model.onnx`, 602 MB) y q4f16 (`onnx/model_q4f16.onnx`, 192 MB); la variante fp16 (`onnx/model_fp16.onnx`) no carga |
| Idiomas soportados | Malayo (ms), ingles (en), chino (zh), tamil (ta) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (opset 18, datos externos); notas de la model card sobre `onnx/model.onnx`, `onnx/model_fp16.onnx` y `onnx/model_q4f16.onnx` |

## Arquitectura y entrenamiento

El modelo deriva de `Suarify/laya-pdpa-my-v2`, un checkpoint de la libreria `laya` con tokenizador mmBERT (tokens especiales `<bos>/<eos>/<mask>/<pad>` con ids 2/1/4/0). La tarea se formula como clasificacion de diez preguntas tipadas: ocho binarias, una de severidad ordenada y una de eleccion multiple sobre el actor de la divulgacion. La secuencia de entrada debe construirse exactamente como `laya.common.build_sequence`:

```
[CLS] <type> question: <ins> [SEP] [MASK] opt0 [MASK] opt1 ... [SEP] state [SEP]
```

con `marker_pos` indicando el indice de cada `[MASK]` y `qtype` (0=choice, 1=score, 2=noul). No es un clasificador de secuencia estandar y transformers.js no puede cargarlo.

El proceso de exportacion incluyo poda de vocabulario decidida unicamente sobre los splits de train y validacion, con seleccion consciente del sistema de escritura: los ids por debajo de 32.000 contenian 28.564 tokens latinos pero solo 571 CJK y 27 tamil, de modo que se conservaron todos los tokens CJK y tamil de un solo caracter y se mantuvo el byte fallback. El tokenizador de este repositorio **no es intercambiable** con el del modelo base: los ids difieren y usar `tokenizer.json` del base lee las respuestas de filas equivocadas. La paridad frente al checkpoint original es de 1,28e-04 de diferencia maxima absoluta en logits, medida en lotes de 1, 3, 8 y 16.

No se detallan en la model card el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO. Si se indica que todos los datos de entrenamiento son sinteticos y que ninguna llamada real ha sido etiquetada. La calibracion ajusto temperaturas `(choice, score, noul) = [10.0, 10.0, 6.747796535491943]`; `choice` y `score` quedan saturadas en el tope de 10,0, por lo que su confianza no es fiable (la exactitud no se ve afectada, ya que la temperatura no altera el argmax), mientras que `noul` si esta genuinamente calibrada.

## Capacidades

- Clasificacion de transcripciones de llamadas frente a diez preguntas tipadas de la PDPA malasia: ocho clases si/no, una severidad ordenada y una eleccion multiple de actor.
- Entrada multimodal de texto con estructura fija: acepta `input_ids`, `attention_mask`, `marker_pos`, `marker_mask` y `qtype`, y devuelve logits por opcion.
- Ejecucion en navegador mediante onnxruntime-web (hay un port funcional de un solo archivo en el directorio `web/` del repo fuente).
- Soporte multilingue para malayo, ingles, chino y tamil, garantizado por la poda consciente del sistema de escritura y el byte fallback.
- Cobertura de identificadores sensibles concretos: el modelo incluye clases especificas para `pdpa_mykad`, `pdpa_bank_card` y `pdpa_credential_otp`, aunque su rendimiento en esas tres clases no esta validado (ver limitaciones).
- No dispone de tool calling, modo de razonamiento extendido ni capacidades de generacion de texto: es exclusivamente un clasificador de opciones.

## Casos de uso

- Triaje de transcripciones en centros de contacto: el modelo clasifica cada llamada frente a las preguntas si/no de la PDPA para priorizar revisiones humanas de cumplimiento. Es adecuado porque el formato de slots `[MASK]` permite plantear diez preguntas sobre la misma llamada sin reentrenar el backbone.
- Deteccion de divulgacion de datos de identificacion malasia (`pdpa_mykad`, `pdpa_bank_card`, `pdpa_credential_otp`) en grabaciones de atencion al cliente: sirve como capa de alerta temprana, siempre con revision humana y consciente de que la precision reportada para estas tres clases no es valida en este build.
- Clasificacion de severidad de incidentes: la pregunta de tipo `score` produce una severidad ordenada que puede alimentar una cola de escalado o un panel de tiques priorizado por riesgo.
- Identificacion del actor de la divulgacion: la pregunta de tipo `choice` permite etiquetar quien filtro la informacion (agente, cliente, sistema), util para auditoria interna; no obstante, `pdpa_actor` se situa en el 50% y no debe usarse como criterio de bloqueo.
- Cumplimiento normativo en despliegue web o edge: la variante q4f16 (192 MB) y el port de onnxruntime-web permiten ejecutar el clasificador en el navegador, reduciendo el envio de transcripciones a servidores externos y facilitando el cumplimiento local de la PDPA.
- Investigacion reproducible y comparativa de metodos: se mantiene publico para reproducir el proceso de poda de vocabulario consciente de escritura y la exportacion ONNX con `MatMulNBitsQuantizer`, como referencia metodologica para encoders multilingues de gran vocabulario.

## Benchmarks y rendimiento

| Variante | Tamano | Exactitud | 1 pregunta, 4 vCPU |
|---|---|---|---|
| `onnx/model.onnx` (fp32) | 602 MB | 90,6% | 1781 ms |
| `onnx/model_fp16.onnx` | — | no carga | — |
| `onnx/model_q4f16.onnx` | 192 MB | 92,2% | 1917 ms |

Advertencia del autor: estas cifras se midieron sobre un split de test cuya linea base de clase mayoritaria es del 81,7% y que contenia **cero filas positivas** para `pdpa_mykad`, `pdpa_bank_card` y `pdpa_credential_otp`. Por tanto, la exactitud citada no dice nada sobre esas tres clases. El corpus se ha vuelto a dividir posteriormente y el autor recomienda la linea v3. Paridad frente al checkpoint original: 1,28e-04 de diferencia maxima absoluta en logits (lotes de 1, 3, 8 y 16).

No se han publicado resultados de MMLU, HumanEval, GSM8K ni de otros benchmarks generales en la informacion disponible.

## Requisitos de hardware

- Variante fp32: 602 MB de pesos; cabe holgadamente en cualquier GPU de consumo con 2 GB o mas de VRAM libre (RTX 3060, RTX 4060, RTX 4090) y tambien en CPU.
- Variante q4f16: 192 MB de pesos; ejecutable en movil, navegador y equipos sin GPU.
- Prestaciones reportadas: 1781 ms por pregunta en 4 vCPU para fp32 y 1917 ms para q4f16 (la cuantizacion no aporta latencia en este caso, solo reduce tamano).
- Despliegue: ONNX Runtime (incluido `onnxruntime-web` en navegador); vLLM, llama.cpp, Ollama y TGI no son opciones aplicables porque no es un modelo de lenguaje generativo. `transformers.js` no puede cargarlo al no ser un clasificador de secuencia estandar.
- La variante `onnx/model_fp16.onnx` no carga y no debe desplegarse.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Estado |
|---|---|---|---|---|---|
| `Suarify/laya-pdpa-onnx-v2-32k` | 150M | 32.000 tokens (segun identificador) | Clasificacion PDPA en 10 preguntas tipadas | Apache 2.0 | Superseded |
| `Suarify/laya-pdpa-my-v2` | 322M | No disponible | Clasificacion PDPA (checkpoint base, framework original) | Apache 2.0 | Base de referencia |
| `Suarify/laya-pdpa-onnx-v3-32k` | No disponible | No disponible | Clasificacion PDPA (build recomendado por el autor) | Apache 2.0 | Recomendado |

No hay en la informacion proporcionada otros modelos comparables de terceros para la tarea especifica de clasificacion de cumplimiento de la PDPA malasia en transcripciones.

## Limitaciones y advertencias

- **Build superado y cifras no validas**: el autor declara explicitamente que este build es superseded y que debe usarse `Suarify/laya-pdpa-onnx-v3-32k`. El split de test tenia cero filas positivas para `pdpa_mykad`, `pdpa_bank_card` y `pdpa_credential_otp`, asi que su exactitud en esas tres clases equivale a responder siempre "no".
- **Sesgo de distribucion**: todo el entrenamiento es sintetico y nunca se ha etiquetado una llamada real. La prevalencia de divulgaciones en el corpus es muy superior a la de produccion, por lo que la precision reportada es optimista en aproximadamente un orden de magnitud.
- **Clase `pdpa_actor` al 50%**: no debe usarse como criterio de bloqueo o gate.
- **Confianza no fiable en `choice` y `score`**: las temperaturas de calibracion estan saturadas en el tope de 10,0, de modo que la confianza derivada de los logits no es interpretable en esas dos preguntas (la exactitud si es correcta).
- **Tokenizador incompatible con el base**: los ids difieren; es obligatorio usar `tokenizer.json` de este repositorio o las respuestas se leeran de filas equivocadas, silenciosamente y sin error.
- **Orden de opciones**: el orden de las opciones debe coincidir con el orden de etiquetas; invertirlo reetiqueta todas las respuestas sin producir error.
- **Requisitos de entrada rigidos**: es necesario construir la secuencia exactamente como `laya.common.build_sequence`, con tokens especiales mmBERT (2/1/4/0) y no `[CLS]/[SEP]`; no funciona con pipelines estandar de clasificacion.
- **Variante fp16 rota**: `onnx/model_fp16.onnx` no carga.
- **Cobertura linguistica tras la poda**: la poda conserva todos los tokens de un solo caracter CJK y tamil y el byte fallback, pero la segmentacion solo se ha medido como "sin cambios" en texto del conjunto de ajuste y "casi identica" en texto reservado.
- **Sin garantia**: el modelo se entrega AS IS, sin garantia de ningun tipo ni cobertura de responsabilidad por parte de Suarify.
- **Alucinacion**: aunque es un clasificador y no genera texto, la salida si/no puede ser incorrecta sin senal de incertidumbre fiable en las preguntas `choice` y `score`.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Suarify/laya-pdpa-onnx-v2-32k
- Modelo base: https://huggingface.co/Suarify/laya-pdpa-my-v2
- Build recomendado (v3): https://huggingface.co/Suarify/laya-pdpa-onnx-v3-32k
