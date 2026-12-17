# onicai/Julia-2-Flash-GGUF

## Resumen

Julia-2-Flash-GGUF es la conversion a formato GGUF de Julia-2-Flash, la version reducida del modelo Julia-2 de Supersonic Labs (20 de sus 24 capas), realizada por onicai. No es una release oficial de Supersonic Labs. El modelo no es un generador de texto al uso: es un "decision model" disenado para responder preguntas estructuradas de opcion multiple o si/no sobre un estado dado (texto o imagen), devolviendo probabilidades por opcion en lugar de texto libre.

Su relevancia practica radica en que permite ejecutar decisiones de triaje, comprobaciones de politica, clasificacion de tipo de documento o analisis de capturas de pantalla en un portatil o en una GPU pequena, con pesos que ocupan entre 682 MB (Q4_K_M) y 1853 MB (f16). El modelo base tiene 666.432.959 parametros y esta etiquetado con la arquitectura `qwen3_5` en los metadatos del Hub, con licencia Apache 2.0.

Segun la model card, el modelo genera texto cero y no calcula: su unica salida son decisiones. Ademas, la version GGUF limita las opciones por pregunta a 52 (frente a 255 del runtime original) y no incluye la torre de audio, por lo que no soporta voz ni llamadas en directo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | qwen3_5 (segun tags del Hub); tipo de decision `openjev` en llama.cpp |
| Parametros totales | 666.432.959 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible de forma explicita; el ejemplo de uso arranca `llama-server` con `-c 8192` |
| Tipos de cuantizacion | f16, Q8_0, Q4_K_M (y variantes `canister` en f16 y Q8_0) |
| Idiomas soportados | en, pt, multilingual |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); proyector multimodal `mmproj` en GGUF f16 |

## Arquitectura y entrenamiento

La model card no detalla la arquitectura interna ni el proceso de entrenamiento del modelo base; solo indica que Julia-2 tiene 24 capas y que Julia-2-Flash usa 20 de ellas. Los tags del Hub apuntan a `qwen3_5` como familia arquitectonica y a `decision-model` como tipo funcional. El modelo se almacena en llama.cpp con el tipo de decision `openjev` y el prompt propio de Julia 2; la capa de respuesta se guarda en la matriz de salida y su bias se omite porque llama.cpp no tiene sitio para el (en 63 preguntas con Julia-2 esto no movio ninguna probabilidad mas de 0,0005).

La conversion se hizo desde `text.safetensors` e `image.safetensors` del modelo original, expandidos de su formato de 2, 4 y 8 bits a float antes de convertir, usando el script `convert_julia_2.py` de este repositorio sobre llama.cpp en la version b13298. llama.cpp no convierte este modelo por si solo. La cuantizacion Q4_K_M se genero con `llama-quantize --output-tensor-type q8_0` a partir del f16. No se dispone de datos sobre numero de tokens de entrenamiento, composicion del dataset ni uso de RLHF o DPO.

## Capacidades

- Decisiones estructuradas sobre texto e imagen: preguntas de tipo si/no (`noul`) y de eleccion entre criterios (`choice`), devolviendo probabilidades por opcion.
- Clasificacion de imagenes y comprension imagen-texto mediante el proyector `mmproj-Julia-2-Flash-f16.gguf` (205 MB).
- Triaje, comprobaciones de politica, identificacion de tipo de documento y analisis de capturas de pantalla.
- Multilingue, con soporte declarado de ingles, portugues y otros idiomas.
- No genera texto libre ni realiza calculos aritmeticos.
- No soporta audio ni llamadas en directo: la torre de audio no esta incluida en estos ficheros.
- Limite de 52 opciones por pregunta con `llama-server` (el runtime original admite 255).
- Las variantes `canister` admiten hasta 255 opciones por pregunta, solo texto, y estan pensadas para `llama_cpp_canister` desde la version v0.26.0.

## Casos de uso

- Triaje de tickets de soporte: el modelo recibe el texto del cliente como `state` y responde con preguntas de eleccion (por ejemplo, equipo responsable entre `billing` y `tech`) y de tipo si/no (por ejemplo, si se trata de un cargo duplicado). Su tamano de 682 MB en Q4_K_M permite desplegarlo en un portatil sin GPU.
- Comprobaciones de politica en pipelines de back-office: se formula una pregunta `noul` con instrucciones sobre la politica aplicable y el modelo devuelve la probabilidad de que el caso cumpla o incumpla, integrable en un flujo automatizado de revision.
- Clasificacion de tipo de documento a partir de capturas o imagenes: con el proyector `mmproj` y el campo `images` en base64, el modelo decide entre categorias definidas en `criteria` sin necesidad de OCR previo.
- Analisis de capturas de pantalla en aplicaciones de soporte: el usuario adjunta una captura y el modelo responde preguntas de eleccion sobre el tipo de error o el area afectada.
- Enrutado de conversaciones en atencion al cliente: preguntas de eleccion con criterios como `billing` o `tech` permiten asignar cada mensaje al equipo adecuado con una sola inferencia.
- Ejecucion on-chain en Internet Computer: las variantes `canister` (Q8_0 recomendado, 720 MB) permiten ejecutar decisiones de hasta 255 opciones dentro de `llama_cpp_canister`, sin salir de la cadena.
- Filtrado previo en pipelines de datos: el modelo puede actuar como clasificador rapido de textos o imagenes antes de pasarlos a un modelo generativo mayor, reduciendo coste computacional.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo reporta fidelidad respecto al runtime original en conjuntos de preguntas:

| Fichero | Tamano | Mismo resultado que el original | Diferencia maxima | Evaluacion |
|---|---|---|---|---|
| `Julia-2-Flash-f16.gguf` | 1853 MB | 299 de 299 | 0,001 | 299 preguntas de texto, `llama-server` en CPU |
| `Julia-2-Flash-Q8_0.gguf` | 990 MB | 298 de 299 | 0,027 | 299 preguntas de texto, `llama-server` en CPU |
| `Julia-2-Flash-Q4_K_M.gguf` | 682 MB | 298 de 299 | 0,22 | 299 preguntas de texto, `llama-server` en CPU |
| `Julia-2-Flash-canister-f16.gguf` | 1345 MB | 300 de 300 | 0,0004 | 300 preguntas de texto, runtime original |
| `Julia-2-Flash-canister-Q8_0.gguf` | 720 MB | 299 de 300 | 0,027 | 300 preguntas de texto, runtime original |

Los tres ficheros de texto dieron la misma respuesta que el original en las 16 preguntas de imagen, usando `mmproj-Julia-2-Flash-f16.gguf`. El f16 no anade precision sobre el original, cuyos pesos ya estaban cuantizados; existe para generar otros tamanos. Q4_K_M es la opcion recomendada por tamano, aunque algunas probabilidades se mueven mas de 0,2.

## Requisitos de hardware

- VRAM estimada: aproximadamente 0,7 GB para Q4_K_M, 1 GB para Q8_0 y 1,9 GB para f16, mas unos 0,2 GB del proyector `mmproj` si se usan imagenes.
- Cabe en cualquier GPU consumer con al menos 2 GB de VRAM (por ejemplo, GTX 1650, RTX 3050 o superiores); tambien funciona en CPU, segun las pruebas de la model card con `llama-server` en CPU.
- GPU de datacenter (A100, H100) no son necesarias; el modelo esta pensado para portatil o GPU pequena.
- Despliegue con `llama-server` de llama.cpp (API `/v1/systemone`), con el comando de ejemplo: `llama-server -m Julia-2-Flash-Q8_0.gguf --mmproj mmproj-Julia-2-Flash-f16.gguf -c 8192 -b 2048 -ub 2048`. Sin imagenes, se omite `--mmproj`.
- Despliegue en Internet Computer con `llama_cpp_canister` (v0.26.0 o superior) usando exclusivamente los ficheros `canister`.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones de modelos comparables en la informacion proporcionada. Como referencia interna de la misma familia, la model card menciona Julia-2 (24 capas, runtime original con hasta 255 opciones por pregunta y soporte de audio) frente a Julia-2-Flash (20 capas, 52 opciones por pregunta con `llama-server` y sin torre de audio). El resto de comparativas con alternativas de la misma categoria: no disponible.

## Limitaciones y advertencias

- El modelo no genera texto ni calcula; cualquier uso que requiera generacion libre o aritmetica queda fuera de su alcance.
- Sin soporte de audio ni llamadas en directo: la torre de audio no esta incluida en los ficheros GGUF.
- Limite de 52 opciones por pregunta con `llama-server`, frente a 255 en el runtime original.
- El estado debe enviarse como texto o como objeto JSON; el runtime original interpreta una lista JSON como partes separadas de texto, imagen y audio, mientras que llama.cpp la inserta como JSON en el prompt, lo que altera ligeramente las probabilidades.
- Los ficheros `canister` solo funcionan con `llama_cpp_canister`; `llama-server` no los carga como modelo de decision.
- En Q4_K_M algunas probabilidades se desplazan mas de 0,2 respecto al original, lo que puede ser relevante en umbrales ajustados.
- El bias de la capa de respuesta se omite en la conversion; en las pruebas con Julia-2 el efecto fue inferior a 0,0005 en 63 preguntas, pero es una desviacion conocida.
- No es una release oficial de Supersonic Labs; para benchmarks y limites hay que consultar la model card original.
- Licencia Apache 2.0, con ficheros `LICENSE` y `NOTICE` en el repositorio; no se indican restricciones adicionales para uso comercial.
- Sesgos conocidos y riesgo de alucinacion: no disponibles en la informacion proporcionada.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/onicai/Julia-2-Flash-GGUF
- Modelo base: https://huggingface.co/SupersonicLabs/Julia-2-Flash
- Version GGUF de Julia-2: https://huggingface.co/onicai/Julia-2-GGUF
- Repositorio llama_cpp_canister: https://github.com/onicai/llama_cpp_canister
- Script de conversion: https://github.com/onicai/llama_cpp_canister/blob/main/scripts/convert_julia_2.py
