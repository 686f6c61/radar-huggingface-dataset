# ooguz/ozgur-kod-235m-onizleme

## Resumen

Özgür Yapay Zeka kod 235M (ÖNİZLEME) es un modelo de generacion de codigo de 239.111.168 parametros entrenado desde cero por el autor de Hugging Face `ooguz`, dentro del proyecto abierto Özgür Yapay Zeka. Su rasgo diferencial es el soporte nativo de relleno intermedio (fill-in-the-middle, FIM) con orden SPM, pensado para integrarse en editores y servidores de inferencia que piden completar codigo entre un prefijo y un sufijo.

La arquitectura replica exactamente la implementacion `qwen3` de llama.cpp (RMSNorm, QK-norm, RoPE NEOX con theta 10.000, SwiGLU y embeddings atados), con 16 capas, `d_model` 1024, 16 cabezas de dimension 64, FFN de 2816 y una ventana de contexto de 2048 tokens. El modelo se distribuye tanto en `safetensors` (float32) como en GGUF f16 listo para llama.cpp y Ollama sin conversion previa.

Se etiqueta explicitamente como "onizleme" (vista previa) porque el conjunto de entrenamiento `kod-v1` incluye dos fuentes cuya licencia libre es discutible (348 documentos traducidos de Bianet y 15.686 documentos de Boletin Oficial y legislacion turca). El autor anuncia una version limpia con el corpus `kod-v2`; hasta entonces el modelo debe tratarse como experimental y no como base de produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo `qwen3` de llama.cpp: RMSNorm (eps 1e-6), QK-norm, RoPE NEOX (theta 10.000), SwiGLU, embeddings atados |
| Parametros totales | 239.111.168 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 2048 tokens |
| Tipos de cuantizacion | GGUF f16 publicado; no se han publicado otras cuantizaciones |
| Idiomas soportados | turco (tr) e ingles (en); el corpus incluye codigo y documentacion tecnica en ambos idiomas |
| Licencia | CC BY-SA 4.0 (pesos); codigo GPL-3.0-or-later; datos con sus licencias originales |
| Formato de pesos | `safetensors` (float32) y GGUF f16 (`qwen3`) |
| Capas | 16 |
| Dimension del modelo (d_model) | 1024 |
| Cabezas de atencion | 16 (dimension de cabeza 64) |
| Dimension FFN | 2816 |
| Vocabulario | 32.768 tokens (BPE a nivel de bytes) |
| Tamano del repositorio | 1,4 GB |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only denso con la misma topologia que `qwen3` en llama.cpp, lo que permite cargar el GGUF directamente en llama.cpp y Ollama sin conversiones. Usa RMSNorm con epsilon 1e-6, normalizacion de consultas y claves (QK-norm), RoPE en convencion NEOX con theta 10.000, activacion SwiGLU y capa de salida atada a los embeddings (`tok.weight`). El tokenizador es un BPE de 32.768 tokens a nivel de bytes con pre-segmentacion equivalente a la regla `qwen2` de llama.cpp, e incorpora los tokens FIM `<|fim_prefix|>`, `<|fim_suffix|>`, `<|fim_middle|>` y `<|fim_end|>`.

El entrenamiento se realizo durante 38.150 pasos con lotes efectivos de 131.072 tokens (8 x 8 de acumulacion x 2048), lo que suma aproximadamente 5,0 mil millones de tokens. Se uso AdamW con decaimiento de pesos 0,1 y recorte de gradiente 1,0, tasa de aprendizaje pico 3e-4 con decaimiento coseno hasta 3e-5 y 2000 pasos de calentamiento, semilla 1234 y precision bf16. El 50 % de las muestras se construyeron en formato FIM con orden SPM y longitudes de fragmento de 256, 512, 1024 y 2048 tokens, con un maximo de 256 tokens en el fragmento intermedio y sin cruzar limites de documento.

El corpus `kod-v1` contiene 5.239.837.572 tokens de entrenamiento con esta composicion: Debian trixie main (solo paquetes con licencia no copyleft: Expat/MIT, BSD, Apache-2.0, ISC, CC0; 18.315 paquetes) 51,3 %; ingles 30,6 %; turco 10,7 %; codigo de AFP, mathlib4 y Metamath (x2) 6,0 %; documentacion de software (CPython, PostgreSQL, libro de Rust, Go, MDN, PHP, python-docs-tr, Laravel; x2) 0,9 %; y pares paralelos OPUS en-tr 0,6 %. El tokenizador se entreno sobre el mismo corpus. Los pesos se publicaron desde un entorno Google Colab con NVIDIA A100-SXM4-40GB, Python 3.13.16 y PyTorch 2.14.1+cu130; dos ejecuciones de 100 pasos previas produjeron salidas identicas bit a bit.

## Capacidades

- Generacion de codigo y autocompletado en modo FIM (relleno intermedio) con orden SPM, disenado para endpoints `/infill` de llama.cpp y para extensiones de editor como llama.vim o llama.vscode.
- Generacion de texto libre y completado de codigo convencional mediante `/completion` o `llama-cli`.
- Manejo de dos idiomas: turco e ingles, tanto en codigo como en documentacion tecnica.
- Vocabulario de codigo amplio derivado de paquetes Debian, bibliotecas matematicas formales (AFP, mathlib4, Metamath) y documentacion de lenguajes y frameworks.
- No se han documentado capacidades de tool calling, function calling, razonamiento multi-paso, agentes, vision ni audio.
- No dispone de modo de razonamiento explicito ni de etiquetas think.
- El contexto efectivo de 2048 tokens limita el trabajo a fragmentos cortos; no esta pensado para repositorios completos.

## Casos de uso

- Autocompletado en el editor: el modelo se conecta al endpoint `/infill` de llama-server con `--spm-infill` y completa lineas o bloques entre un prefijo y un sufijo, con una ventana de 2048 tokens suficiente para funciones y clases de tamano pequeno.
- Extensiones de IDE tipo llama.vim o llama.vscode: el GGUF f16 se sirve localmente sin conversion y responde a peticiones FIM con temperatura 0, lo que da un asistente de codigo determinista y de baja latencia en portatiles.
- Prototipado de pipelines de FIM: al estar entrenado con un 50 % de muestras FIM en orden SPM, sirve para validar integraciones de editores o de servidores de inferencia antes de pasar a un modelo mayor con el mismo protocolo de tokens.
- Generacion de fragmentos de codigo en turco e ingles: util en proyectos con documentacion o comentarios en turco, donde modelos entrenados solo en ingles rinden peor en las instrucciones en lengua turca.
- Experimentacion academica y de investigacion reproducible: el proyecto publica codigo de entrenamiento, tokenizador, manifiestos de datos y sumas SHA-256, de modo que el modelo puede reentrenarse desde cero con los mismos datos y semilla.
- Pruebas de cuantizacion y despliegue en llama.cpp: el GGUF f16 de 479.419.520 bytes y 178 tensores sirve como referencia para evaluar cuantizaciones posteriores y medir el impacto en calidad en tareas FIM.
- Entornos sin GPU: al ser un modelo de 239 millones de parametros, puede ejecutarse en CPU con llama.cpp u Ollama para tareas de autocompletado puntuales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona perdidas de validacion calculadas sobre 20 x 8 x 2048 tokens en el ultimo paso, pero no incluye la tabla de valores en el texto disponible.

## Requisitos de hardware

- VRAM estimada: el GGUF f16 ocupa 479.419.520 bytes (unos 0,48 GB) mas la cache KV; el `safetensors` en float32 ronda 1 GB. Con contexto 2048 y 16 capas de 16 cabezas, la cache KV es pequena (del orden de decenas de MB), por lo que la inferencia cabe en menos de 1 GB de memoria.
- GPU recomendadas: no se especifican; el entrenamiento se realizo en una NVIDIA A100-SXM4-40GB, pero para inferencia cualquier GPU consumer es suficiente.
- Cabe en GPU consumer: si, en tarjetas con al menos 1-2 GB de VRAM (por ejemplo GTX 1650, RTX 3050, RTX 4090, entre otras). Tambien funciona en CPU.
- Opciones de despliegue: llama.cpp (`llama-server`, `llama-cli`), Ollama (con un Modelfile que define la plantilla FIM y los tokens de parada), y cualquier runtime compatible con GGUF `qwen3`. No se ha publicado integracion con vLLM ni TGI; la carga en PyTorch requiere la clase `KodModel` del repositorio, no el formato `transformers`.
- Latencia y throughput estimados: no disponibles. El modelo esta pensado para temperatura 0 y `num_ctx` 2048 en Ollama, lo que sugiere respuestas cortas y deterministas, pero no hay cifras publicadas.

## Comparativa con modelos similares

No se han publicado comparativas con modelos similares en la informacion disponible. Los modelos de codigo de tamano comparable (por ejemplo, series de 100-300 millones de parametros de otros proyectos) no aparecen citados en la model card y no se dispone de datos de rendimiento para establecer una comparacion rigurosa.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| ooguz/ozgur-kod-235m-onizleme | 239.111.168 | 2048 | CC BY-SA 4.0 | Hugging Face (safetensors + GGUF) |
| Alternativas de tamano similar | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Estado de vista previa: el corpus `kod-v1` incluye 348 documentos traducidos de Bianet con aviso de "Todos los derechos reservados" en el sitio de origen y 15.686 documentos de Boletin Oficial y legislacion turca cuya inclusion en el ambito del articulo 31 de la ley FSEK es discutible; esto compromete la afirmacion del proyecto de que los datos de entrenamiento son de licencia libre.
- Licencia CC BY-SA 4.0 en los pesos: permite uso comercial, pero obliga a compartir obras derivadas bajo la misma licencia y a dar atribucion; conviene revisar las implicaciones antes de integrarlo en productos propietarios.
- El codigo del proyecto esta bajo GPL-3.0-or-later, lo que afecta a quien reutilice el codigo de entrenamiento o inferencia.
- Ventana de contexto muy limitada (2048 tokens): no es adecuado para autocompletado sobre archivos largos ni para razonamiento multi-paso.
- Modelo de 239 millones de parametros entrenado con aproximadamente 5.000 millones de tokens: la capacidad de razonamiento y de generacion de codigo complejo es reducida en comparacion con modelos de mayor tamano; se espera una tasa de alucinacion apreciable en tareas abiertas.
- Solo turco e ingles; no se ha documentado rendimiento en otros idiomas.
- No soporta tool calling, agentes ni modo de razonamiento explicito.
- Requiere `--spm-infill` en llama-server para que el orden de los tokens FIM coincida con el del entrenamiento; sin ese flag el comportamiento FIM puede degradarse.
- No es compatible con `transformers` de forma directa: la carga en PyTorch exige el codigo del repositorio y un script de preparacion.
- El modelo no debe considerarse estable para produccion hasta que se publique la version limpia con `kod-v2`.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ooguz/ozgur-kod-235m-onizleme
- Repositorio del proyecto: https://github.com/ooguz/ozgur-yz
- Codigo del modelo: https://github.com/ooguz/ozgur-yz/blob/main/kod_ana/egit/kod_model.py
- Tokenizador: https://github.com/ooguz/ozgur-yz/blob/main/kod_ana/tokenizer/bpe_kod.py
- Release `kod-235m-onizleme`: https://github.com/ooguz/ozgur-yz/releases/tag/kod-235m-onizleme
- Dataset de entrenamiento: https://huggingface.co/datasets/ooguz/ozgur-yz-veri
