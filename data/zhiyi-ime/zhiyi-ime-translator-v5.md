# zhiyi-ime/zhiyi-ime-translator-v5

## Resumen

Zhiyi translation model V5-1226-0.5B es un modelo especializado en traduccion offline disenado para el metodo de entrada (IME) Zhiyi. Desarrollado por zhiyi-ime, traduce candidatos de texto y frases entre nueve idiomas (chino, ingles, japones, coreano, frances, aleman, espanol, ruso y vietnamita) mientras el usuario escribe, e incorpora una cabeza de etiquetado gramatical (part-of-speech) para los candidatos.

El modelo parte de NiuTrans/LMT-60-0.6B, al que se le eliminan 8 de sus 28 capas para quedarse en 20 capas y unos 470 millones de parametros. La innovacion principal de la version V5 es el uso del contexto previo al cursor: la traduccion del candidato continua la frase anterior en lugar de traducirse como una unidad aislada, ajustando sujeto, persona, numero y tiempo verbal. Frente a la version anterior (V5-1209), mejora la traduccion de frases completas, con un 60 % de preferencias en comparacion ciega y +0,3 en COMET-22 sobre FLORES-200.

Es relevante ahora porque cubre un caso de uso muy concreto (traduccion de baja latencia integrada en un teclado o IME) con solo 470M de parametros y pesos GGUF de ~330 MB, lo que permite ejecucion local en CPU o GPU de gama baja sin conexion a red.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3 (`Qwen3ForCausalLM`), 20 capas, hidden size 1024, embeddings de entrada atados a la capa de salida |
| Parametros totales | ~470 M (470.202.368 segun metadatos del Hub) |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | no disponible (en entrenamiento se usa el contexto de los ultimos 80 caracteres antes del cursor) |
| Tipos de cuantizacion | float32 (checkpoint original), GGUF Q4_K_M (~322 MB), GGUF Q4_K_M con cabeza POS (~332 MB) |
| Idiomas soportados | chino, ingles, japones, coreano, frances, aleman, espanol, ruso, vietnamita |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (float32), GGUF (Q4_K_M) |

## Arquitectura y entrenamiento

El modelo es un transformer decodificador tipo Qwen3 con 20 capas, dimension oculta de 1024 y embeddings de entrada compartidos con la capa de salida, para un total de 470M de parametros. Se obtiene a partir de NiuTrans/LMT-60-0.6B recortando 8 de sus 28 capas. Una cabeza adicional de part-of-speech (10 MB, en `pos_head/` y en los metadatos `zhiyi.pos_head.*` del GGUF con sufijo `-pos`) se ejecuta de forma separada o integrada segun el runtime.

El entrenamiento parte del modelo base preentrenado y cubre de forma conjunta tres tareas: traduccion de frases completas, traduccion de candidatos con y sin texto previo, y desambiguacion de palabras ambiguas. Se emplean modelos profesor: Hy-MT2-7B, Hy-MT2-30B-A3B, Hy-MT3-7B y Qwen3.8-27B. Las fuentes de texto incluyen SkyPile-150B, LCCC, C4, mC4, FineWeb-2, la Wikipedia en cantonés y Tatoeba. El modelo se entrena con un prompt fijo concreto (con etiquetas `im_start`/`im_end` y una linea `Context:` opcional) en lugar del formato de chat de LMT-60; otros prompts degradan notablemente el rendimiento. La decodificacion recomendada es greedosa con parada en la etiqueta `im_end`.

## Capacidades

- Traduccion de texto entre 9 idiomas (zh, en, ja, ko, fr, de, es, ru, vi) en cualquier direccion.
- Traduccion en contexto: el candidato continua la frase previa al cursor, ajustando sujeto, persona, numero y tiempo verbal (por ejemplo, el contexto "我今天很" con el candidato "想你" produce "miss you", no "I miss you.").
- Traduccion de frases completas y de candidatos aislados.
- Cabeza de etiquetado gramatical (part-of-speech) sobre el candidato, disponible en el checkpoint transformers y en el GGUF `-pos` para el llama-server parcheado de Zhiyi IME.
- Desambiguacion de palabras polisemicas usando el contexto (por ejemplo, "bank" segun la frase previa).
- Soporte de contexto multilingue donde el contexto y el candidato pueden estar en idiomas distintos.
- No dispone de tool calling, capacidades de agente, vision ni audio segun la informacion disponible.

## Casos de uso

- Autocompletado en IME de escritorio o movil: el modelo traduce el candidato en tiempo real mientras el usuario escribe, usando los ultimos 80 caracteres como contexto; con 322 MB en Q4_K_M cabe en memoria y da latencia de milisegundos en CPU.
- Traduccion offline sin red: al ser un modelo de 470M y licencia Apache 2.0, puede empaquetarse en una aplicacion de escritorio que no dependa de una API externa.
- Asistentes de escritura en contextos bilinguo: el usuario escribe en su idioma nativo y obtiene la traduccion del candidato al idioma destino manteniendo la concordancia con la frase anterior.
- Aplicaciones de correo o chat en empresas con varios idiomas: la traduccion se hace en el dispositivo antes de enviar o al recibir, evitando enviar el texto a servidores externos.
- Etiquetado gramatical de candidatos para herramientas linguisticas: la cabeza POS permite mostrar la categoria gramatical del candidato en un corrector o diccionario (usando el GGUF `-pos` o el checkpoint transformers).
- Desambiguacion en traduccion asistida: con el prompt adecuado, palabras ambiguas como "bank" o "tiempo" se traducen segun la frase precedente.
- Integracion en pipelines de traduccion de frases cortas (subtitulos, mensajes de chat, formularios) con la ventaja de un modelo muy pequeno y cuantizable que corre en un portatil.

## Benchmarks y rendimiento

Los resultados publicados por el autor en la model card indican mejoras de la version V5-1226 respecto a V5-1209:

| Metrica | Resultado | Comparacion |
|---|---|---|
| COMET-22 en FLORES-200 | +0,3 sobre V5-1209 | version anterior del mismo modelo |
| COMET-22 en WMT24++ | +0,2 sobre V5-1209 | version anterior del mismo modelo |
| Comparacion ciega de traduccion de frases | 60 % preferido sobre V5-1209 | empates excluidos, juez de eleccion binaria |
| Casos escritos a mano (candidatos en contexto) | 67 aciertos exactos | 72 en V5-1209 |
| Candidatos en contexto (juez) | sin diferencia observable | frente a V5-1209 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: unos 0,9-1,0 GB en float32 (checkpoint original) y unos 0,35-0,45 GB en la cuantizacion Q4_K_M GGUF.
- GPU recomendadas: cualquier GPU moderna con al menos 1 GB de VRAM disponible; en la practica funciona bien en CPU y en GPUs integradas. No necesita A100, H100 ni RTX 4090.
- Cabe en GPU de consumo: si, incluso en modelos basicos (GTX 1650, RTX 3060, integradas modernas), y tambien en CPU.
- Opciones de despliegue: transformers (con `apply_chat_template`), llama.cpp (`llama-server` o `llama-cli`), y cualquier runtime compatible con GGUF. El modelo es compatible con TGI y endpoints.
- Latencia y throughput: no disponibles. Por el tamano (470M parametros y ~330 MB en Q4_K_M) se espera una latencia de decenas de milisegundos en CPU y de milisegundos en GPU, coherente con un caso de uso de IME, pero el autor no publica mediciones concretas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| zhiyi-ime-translator-v5 (este) | ~470M | no disponible (contexto de 80 caracteres en entrenamiento) | 9 | Apache 2.0 | Especializado en traduccion de candidatos IME y continuacion en contexto |
| NiuTrans/LMT-60-0.6B (modelo base) | ~600M | no disponible | multilingue | no disponible | Modelo preentrenado del que se recortan 8 capas; no incluye cabeza POS ni entrenamiento especifico de IME |
| Hy-MT3-7B (modelo profesor usado) | ~7B | no disponible | multilingue | no disponible | Mucho mas grande; utilizado como profesor, no es un sustituto directo en dispositivos |
| Qwen3.8-27B (modelo profesor usado) | ~27B | no disponible | multilingue | no disponible | Utilizado como profesor; requiere hardware muy superior |

## Limitaciones y advertencias

- El modelo funciona con un prompt concreto muy especifico; otros prompts dan resultados mucho peores, por lo que la integracion debe respetar el formato exacto con etiquetas `im_start`/`im_end` y la linea `Context:` opcional.
- En candidatos en contexto, la version V5-1226 obtiene 67 aciertos exactos frente a 72 de V5-1209 en los 100 casos escritos a mano; puede ser ligeramente peor en esos casos concretos.
- La traduccion de un candidato en contexto no repite el texto previo ni anade puntuacion o mayuscula que no corresponda; esto puede sorprender a quien espere una frase independiente.
- Los errores tipograficos o de conversion (por ejemplo, caracteres homofonos incorrectos) se traducen tal cual, sin autocorreccion, por lo que la salida puede ser incorrecta.
- Sesgos conocidos: no disponible.
- Riesgo de alucinacion: moderado en un modelo de 470M; no disponible dato especifico del autor.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificacion y redistribucion; citar licencia y aviso de copyright.
- Caveat importante: la ventana de contexto en produccion esta pensada para unos 80 caracteres previos al cursor; textos largos no estan soportados explicitamente.
- La cabeza POS solo esta disponible en el checkpoint transformers (`pos_head/`) y en el GGUF `-pos` para el llama-server parcheado; en el GGUF estandar no esta.

## Enlaces

- Hugging Face: https://huggingface.co/zhiyi-ime/zhiyi-ime-translator-v5
- Repositorio de Zhiyi IME: https://github.com/dd1000001000/zhiyi_ime
- Modelo base: https://huggingface.co/NiuTrans/LMT-60-0.6B
- Modelo profesor Hy-MT3-7B: https://huggingface.co/tencent/Hy-MT3-7B
- Modelo profesor Qwen: https://huggingface.co/Qwen
- Revision V5-1209 en el historial del repo: `53ff773`
