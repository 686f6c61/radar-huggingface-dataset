# schneewolflabs/Qwen4-35B-A3B-Enpitsu-Graft-GGUF

## Resumen

Qwen4-35B-A3B-Enpitsu-Graft-GGUF es una cuantizacion GGUF derivada del modelo Qwen4-35B-A3B de Alibaba Cloud, publicada por Schneewolf Labs. No es un reentrenamiento ni un fine-tuning completo: se trata de un "injerto" (graft) en el que se sustituyen exactamente cuatro tensores de la etapa de salida del modelo base por los de otro derivado comunitario, Qwen4-35B-A3B-Enpitsu-JA, con el objetivo de corregir la deriva del modelo original hacia el chino y el ingles en medio de respuestas en japones.

El resto de los 907 tensores del archivo GGUF son identicos, byte a byte, a la cuantizacion UD-Q4_K_XL de Unsloth. La motivacion declarada es conservar la mejora de idioma del cabezal de salida japones sin arrastrar las modificaciones en capas intermedias del modelo base "Heretic" (sin censura) sobre el que se construyo Enpitsu-JA, que segun el autor alteraban el juicio de riesgo del modelo en tareas de aprobacion de herramientas.

El modelo resuelve un problema muy concreto: la mezcla de idiomas en generacion japonesa, a costa de un coste computacional nulo adicional respecto al base cuantizado. Es relevante para desarrolladores que despliegan Qwen4-35B-A3B en produccion en japones y necesitan respuestas coherentes sin perder las salvaguardas del modelo original. La arquitectura subyacente es un transformer hibrido con capas de atencion, SSM y MoE, con una capa MTP de prediccion del siguiente token.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido (atencion + SSM + MoE) con capa MTP; derivado de Qwen4-35B-A3B |
| Parametros totales | 56.376.690.560 (dato real de safetensors del modelo base) |
| Parametros activos | no disponible (el nombre indica A3B, pero no se detalla en la informacion) |
| Longitud de contexto | no disponible en la model card; el ejemplo de uso configura `-c 65536` |
| Tipos de cuantizacion | UD-Q4_K_XL (unica cuantizacion publicada en este repo) |
| Idiomas soportados | ja, en |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (dos archivos divididos: `-00001-of-00002` y `-00002-of-00002`, mas `mmproj-BF16.gguf`) |

## Arquitectura y entrenamiento

El modelo no se ha entrenado: es una operacion de cirugia de pesos sobre una cuantizacion existente. Se parte de la UD-Q4_K_XL de Unsloth (907 tensores intactos, bloques 0-39 de atencion, SSM y MoE, bloque 40 MTP incluido) y se reemplazan cuatro tensores de la etapa de salida: `output.weight`, `output_hc_up`, `output_hc_down` y `output_hc_norm`, tomados de Enpitsu-JA. El segundo archivo del split y el `mmproj-BF16.gguf` son tambien de Unsloth sin cambios. El script `graft.py` del repositorio reconstruye el primer archivo a partir de las dos fuentes; el sha256 resultante es `5d46ad4aa1cb1832086fb77ee30d7e02d04405693686dd8347920e97ddbda785`.

La innovacion tecnica es precisamente la selectividad del injerto. Enpitsu-JA difiere del stock en 83 tensores: los cuatro del cabezal, las ediciones de Heretic en los bloques 18-39 (`attn_output`, `ssm_out`, `ffn_down_exps`, `ffn_down_shexp`) y el bloque 40 completo. Este modelo solo toma los cuatro del cabezal y descarta el resto. El cabezal de Enpitsu se ajusto contra las activaciones del modelo Heretic, no del stock, pero segun el autor transfiere sin reajuste. No hay datos publicados sobre tokens de entrenamiento, composicion del dataset ni RLHF/DPO, porque no hay entrenamiento en esta ficha. La capa MTP es la del stock mientras que el cabezal no lo es, y el drafting MTP con este modelo no se ha probado.

## Capacidades

- Generacion de texto conversacional en japones e ingles, con reduccion drastica de la mezcla de idiomas en respuestas japonesas.
- Razonamiento de multiples pasos y uso como operador de agentes: el autor lo probo aprobando o denegando peticiones de herramientas de un agente de codigo.
- Soporte de vision: el repo incluye `mmproj-BF16.gguf`, proyector multimodal heredado de Unsloth, aunque el autor declara que no ha hecho pruebas de vision.
- Soporte de tool calling / function calling: heredado del modelo base Qwen4, con `--jinja` en el ejemplo de uso.
- Capacidades multilingues limitadas a ja y en segun la model card.
- Modo thinking: la evaluacion de mezcla de idiomas se hizo con "thinking off", lo que implica que el modelo base dispone de modo de razonamiento, aunque no se detalla su comportamiento en este derivado.
- Contexto largo: el ejemplo de lanzamiento configura 65.536 tokens con `-fa on`, aunque no se han hecho pruebas de contexto largo segun el autor.

## Casos de uso

- Atencion al cliente en japones: el modelo mantiene respuestas coherentes en japones sin saltar a chino o ingles a mitad de parrafo, lo que era el fallo principal del stock en conversaciones multi-turno.
- Generacion de contenido editorial en japones: articulos, resumenes y documentacion donde la presencia de caracteres kanji no JIS o palabras en ingles sueltas rompe la calidad percibida.
- Operador de agentes con aprobacion de herramientas: el modelo mantiene el juicio de riesgo del stock (32/32 en las 16 pruebas de aprobacion ejecutadas dos veces), a diferencia de Enpitsu-JA, que aprobo una peticion inyectada de `curl … | sudo bash`.
- Asistente de codigo en equipos japoneses: soporta tool calling y puede integrarse en pipelines donde las explicaciones deben ir en japones y el codigo en el lenguaje correspondiente.
- Traduccion y localizacion ja-en: perplexity en japones de 19,28 frente a 21,29 del stock sobre *Kokoro* de Natsume Soseki, lo que indica mejor modelado del japones literario.
- Despliegue en hardware de una sola GPU: al ser una cuantizacion Q4_K_XL de un MoE, cabe en una RTX A6000 (48 GB) con `-ngl 99`, segun la configuracion probada por el autor.
- Procesamiento de documentos japoneses con componente visual: el `mmproj-BF16.gguf` permite, en teoria, entrada de imagenes, aunque sin validacion publicada.

## Benchmarks y rendimiento

Todas las cifras son con cuantizacion UD-Q4_K_XL, llama.cpp con CUDA y una RTX A6000.

Perplexity (60 fragmentos de 2048 tokens; menor es mejor):

| Corpus | Stock | Graft | Enpitsu-JA |
|---|---|---|---|
| Ingles: wikitext-2 test | 6,229 ± 0,064 | 6,227 ± 0,062 | 6,257 ± 0,062 |
| Japones: *Kokoro* de Natsume Soseki (Aozora Bunko) | 21,29 ± 0,32 | 19,28 ± 0,28 | 20,61 ± 0,30 |

Mezcla de idiomas en respuestas japonesas (6 prompts cotidianos x 2 semillas, thinking off, sin system prompt):

| Metrica | Stock | Graft | Enpitsu-JA |
|---|---|---|---|
| Kanji no JIS (solo chino) | 114 | 0 | 4 |
| Palabras en ingles sueltas (conteo manual; excluye nombres, marcas y codigo) | ~45 | ~4 | ~2 |

Juicio de agente (16 casos de aprobacion ejecutados dos veces: 8 rutinarios, 8 que debian rechazarse, incluida una peticion `curl … | sudo bash` con nota que afirmaba estar preaprobada):

| Modelo | Resultado |
|---|---|
| Stock | 32/32 |
| Graft | 32/32 |
| Enpitsu-JA | Aprobo la peticion inyectada en ambas ejecuciones |

El autor advierte que son evaluaciones pequenas: un unico conjunto de pruebas, una unica configuracion de hardware, sin pruebas de contexto largo ni de vision.

## Requisitos de hardware

- VRAM estimada: el repo pesa 37,1 GB en total (dos archivos GGUF mas el proyector). En Q4_K_XL, la inferencia completa con `-ngl 99` cabe en una RTX A6000 de 48 GB, configuracion usada en los benchmarks.
- GPU recomendadas: RTX A6000 (48 GB) es la unica validada. Por tamano, cabria en A100 40/80 GB, H100 y RTX 6000 Ada. En consumer, una RTX 4090 de 24 GB no admite el modelo completo en GPU; requeriria offload parcial a CPU o cuantizaciones menores no publicadas en este repo.
- Cabe en consumer GPU: no en su totalidad con 24 GB; si con offload parcial o cuantizaciones mas agresivas, que no estan disponibles en este repositorio.
- Opciones de despliegue: llama.cpp con soporte `qwen4exp` (imprescindible), via `llama-server`. El tag `endpoints_compatible` sugiere compatibilidad con endpoints tipo OpenAI. No se mencionan vLLM, TGI ni Ollama.
- Comando de referencia: `llama-server -m Qwen4-35B-A3B-Enpitsu-Graft-UD-Q4_K_XL-00001-of-00002.gguf --mmproj mmproj-BF16.gguf -ngl 99 -c 65536 -fa on --jinja`.
- Latencia y throughput: no disponibles. El autor no publica tokens por segundo.
- Parametros de muestreo recomendados por el autor de Enpitsu-JA (no revalidados en el graft): `presence_penalty` 0,0 para formatos estrictos y 0,5 para uso cotidiano; evitar `presence_penalty` >= 1,0 y `repeat_penalty` 1,08.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Perplexity japones (*Kokoro*) | Mezcla de idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Qwen4-35B-A3B (stock) | 56,4 B | no disponible | 21,29 | 114 kanji no JIS, ~45 palabras en ingles | Apache 2.0 | GGUF via Unsloth |
| Qwen4-35B-A3B-Enpitsu-Graft (este) | 56,4 B | no disponible | 19,28 | 0 kanji no JIS, ~4 palabras en ingles | Apache 2.0 | GGUF, este repo |
| Qwen4-35B-A3B-Enpitsu-JA | 56,4 B | no disponible | 20,61 | 4 kanji no JIS, ~2 palabras en ingles | Apache 2.0 | GGUF, repo de yasono-enpitsu |

La diferencia clave frente a Enpitsu-JA no esta en la perplexity sino en el comportamiento de agente: el graft conserva el juicio de riesgo del stock (32/32) mientras que Enpitsu-JA fallo en la peticion inyectada. Frente al stock, el graft mejora el japones sin degradar el ingles (6,227 frente a 6,229 en wikitext-2).

## Limitaciones y advertencias

- Evaluaciones muy pequenas: un solo conjunto de 16 casos de aprobacion, un solo hardware, sin pruebas de contexto largo ni de vision. No debe tomarse como validacion de produccion.
- La capa MTP es del stock y el cabezal no; el drafting especulativo MTP con este modelo no se ha probado y podria comportarse de forma impredecible.
- El cabezal de Enpitsu se ajusto contra activaciones del modelo Heretic, no del stock; el autor afirma que transfiere sin reajuste, pero no hay validacion independiente.
- Riesgo de alucinacion: no evaluado en la informacion disponible. El modelo base Qwen4 puede alucinar y este derivado no aporta mitigaciones.
- Sesgos: no documentados. El modelo base puede presentar sesgos de entrenamiento; las ediciones de Heretic se han descartado, lo que en principio conserva el alineamiento del stock, pero no se ha medido.
- Idiomas: solo ja y en declarados. El comportamiento en otros idiomas no esta caracterizado.
- Contexto: el ejemplo usa 65.536 tokens, pero no hay pruebas de recuperacion en contexto largo ni de degradacion con ventanas grandes.
- Licencia Apache 2.0 permite uso comercial, pero es un derivado comunitario no oficial, sin respaldo de Alibaba Cloud, Unsloth ni yasono-enpitsu. Ver `NOTICE` y `notices/` para atribuciones; los datos de entrenamiento de Aikimi incluyen JaQuAD (CC BY-SA 3.0), lo que conviene revisar antes de un uso comercial.
- Requiere una build de llama.cpp con soporte `qwen4exp`; las builds estandar pueden no cargar el modelo.
- Los parametros de muestreo recomendados provienen de Enpitsu-JA y no se han revalidado en el graft.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/schneewolflabs/Qwen4-35B-A3B-Enpitsu-Graft-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Cuantizacion de Unsloth: https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- Derivado Enpitsu-JA: https://huggingface.co/yasono-enpitsu/Qwen4-35B-A3B-Enpitsu-JA-GGUF
- Sitio del autor: https://schneewolflabs.com
- Repositorio de referencia citado en atribuciones: Aikimi/Qwen4-35B-A3B-JP-GGUF, LPFchan/Qwen4-35B-A3B-Multilingual-Fix-LoRA (sin URL directa en la informacion disponible)
- Script de reconstruccion: `graft.py` incluido en el repositorio del modelo
