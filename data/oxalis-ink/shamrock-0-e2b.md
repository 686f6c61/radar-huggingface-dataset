# oxalis-ink/shamrock-0-e2b

## Resumen

shamrock-0-e2b es un ajuste fino (fine-tune) del modelo multimodal Gemma 4 E2B de Google DeepMind, desarrollado por Oxalis (oxalis.ink) para las funciones de aprendizaje de idiomas de su aplicación de escritorio: traducción por cámara, traducción de texto, tutor conversacional, práctica oral y diccionario, con foco en japones, coreano y chino simplificado. El modelo parte de la variante instructiva google/gemma-4-E2B-it y conserva su naturaleza image-text-to-text, de modo que acepta imagenes y texto como entrada y genera texto.

El checkpoint publicado es un merge en fp16 de 5.104.297.504 parametros (aproximadamente 5,1 mil millones), distribuido en un repositorio de 89,6 GB que incluye ademas conversiones GGUF (q4_k_m con proyector multimodal f16), una build MLX de 4 bits para Apple Silicon, una build MLX movil sin audio y un drafter de prediccion multi-token (MTP) para decodificacion especulativa. La relevancia actual del modelo es acotada: no es un modelo de proposito general, sino un componente vertical de producto, tal y como advierte el propio autor.

La licencia es CC BY-NC 4.0 sobre las modificaciones de Oxalis, mientras que los pesos base de Gemma 4 se rigen por Apache 2.0. Esto implica que el uso comercial del fine-tune no esta permitido sin licencia aparte, un factor determinante a la hora de evaluarlo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal derivado de Gemma 4 E2B (image-text-to-text); incluye cabecera MTP para decodificacion especulativa |
| Parametros totales | 5.104.297.504 (5,1 B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF q4_k_m, GGUF f16 (proyector multimodal), MLX 4-bit, MLX mobile, MTP drafter Q8_0 y MLX 8-bit |
| Idiomas soportados | Japones, coreano y chino simplificado (objetivo declarado); el resto no disponible |
| Licencia | CC BY-NC 4.0 para las modificaciones de Oxalis; pesos base Gemma 4 bajo Apache 2.0 |
| Formato de pesos | safetensors (fp16 merged), GGUF, MLX |

## Arquitectura y entrenamiento

El modelo es un fine-tune y merge de google/gemma-4-E2B-it, un transformer multimodal de Google DeepMind que procesa imagenes y texto. El autor no detalla en la model card el volumen de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO adicionales sobre el modelo base; esa informacion figura como no disponible.

La innovacion tecnica destacable es la incorporacion de un drafter de prediccion multi-token (MTP) para decodificacion especulativa, publicado en dos formatos: `mtp-shamrock-0-e2b-Q8_0.gguf` para llama.cpp (se sirve con `--spec-type draft-mtp`) y la misma cabecera en formato Hugging Face bajo `MTP/assistant/`, que tambien actua como drafter de la build MLX. Esta arquitectura permite acelerar la generacion al proponer varios tokens por paso y validarlos con el modelo principal. El repositorio incluye ademas un proyector multimodal separado (`mmproj-shamrock-0-e2b-f16.gguf`), lo que confirma que la torre de vision se mantiene operativa en la conversion GGUF.

## Capacidades

- Generacion de texto conversacional y multimodal (image-text-to-text) heredada de Gemma 4 E2B.
- Traduccion de texto y traduccion por camara en japones, coreano y chino simplificado.
- Funcion de tutor conversacional y practica oral (talk) dentro de la app Oxalis.
- Consulta tipo diccionario sobre los idiomas objetivo.
- Decodificacion especulativa mediante drafter MTP para reducir latencia.
- Despliegue en llama.cpp, MLX (incluido mlx-vlm) y MLX movil para Apple Silicon.
- Tool calling, soporte de agentes, modo thinking o capacidades de audio: no disponibles en la informacion proporcionada.

## Casos de uso

- Traduccion por camara en movilidad: el modelo recibe una imagen con texto en japones, coreano o chino y devuelve la traduccion, aprovechando su naturaleza image-text-to-text y el proyector multimodal incluido en la build GGUF.
- Traduccion de texto integrada en escritorio: su tamano de 5,1 B permite ejecutarlo en local junto a la aplicacion Oxalis, sin depender de una API externa.
- Tutor de idiomas conversacional: el ajuste fino esta orientado a las superficies de aprendizaje de Oxalis, por lo que encaja en dialogos guiados multi-turno dentro de esa app.
- Practica oral y funciones de "talk": la build MLX movil (sin audio) y la build MLX de escritorio cubren distintos entornos de Apple Silicon para estas interacciones.
- Diccionario contextual: consultas puntuales de vocabulario con generacion breve y baja latencia gracias al drafter MTP.
- Prototipado e investigacion sobre decodificacion especulativa: el par modelo + drafter MTP publicado permite experimentar con `--spec-type draft-mtp` en llama.cpp y medir aceleraciones reales.
- Evaluacion de pipelines multimodales en local: util para comparar el rendimiento de GGUF q4_k_m frente a MLX 4-bit en el mismo hardware Apple.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma oficial. Como referencia de orden de magnitud para 5,1 B parametros, la build GGUF q4_k_m ronda los 3-4 GB y el checkpoint fp16 completo requiere aproximadamente 10 GB solo para pesos.
- GPU recomendadas: no disponibles en la informacion proporcionada; el autor publica builds especificas para Apple Silicon (MLX y MLX movil) y para llama.cpp.
- Cabe en GPU de consumo: previsiblemente si en configuraciones de 8-16 GB con cuantizacion q4_k_m, aunque el autor no lo confirma.
- Opciones de despliegue: llama.cpp (con `--spec-type draft-mtp` para el drafter), MLX con mlx-vlm, MLX movil y transformers para el checkpoint fp16.
- Latencia y throughput: no disponibles; la inclusion del drafter MTP sugiere que el autor prioriza reducir la latencia en inferencia local.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Enfoque |
|---|---|---|---|---|
| shamrock-0-e2b | 5,1 B | no disponible | CC BY-NC 4.0 (modificaciones) | Fine-tune vertical para aprendizaje de idiomas en la app Oxalis |
| google/gemma-4-E2B-it | no disponible | no disponible | Apache 2.0 | Modelo base multimodal de proposito general |
| Alternativas de traduccion especializada | no disponible | no disponible | no disponible | No se dispone de datos comparables en la informacion proporcionada |

La comparacion cuantitativa con otros modelos de la misma categoria no esta disponible; el propio autor advierte que el fine-tune rinde mal fuera de la aplicacion Oxalis, por lo que la comparacion con modelos generalistas no seria representativa.

## Limitaciones y advertencias

- El autor advierte explicitamente de que el modelo "rendira mal fuera de la app Oxalis"; no es un modelo de proposito general.
- La licencia CC BY-NC 4.0 prohibe el uso comercial, incluida la venta de pesos, el servicio en productos o APIs de pago y la integracion en aplicaciones comerciales; requiere licencia aparte via oxalis.ink.
- Los pesos base de Gemma 4 estan sujetos a la licencia de Gemma 4 (Apache 2.0 segun la model card), con obligaciones de atribucion y aviso que deben respetarse.
- No se documentan sesgos conocidos, tasas de alucinacion ni limitaciones de contexto o idioma mas alla de los tres idiomas objetivo.
- El repositorio pesa 89,6 GB, lo que complica su descarga y almacenamiento frente a las builds cuantizadas.
- La build MLX movil tiene el audio eliminado, por lo que no cubre funciones de voz.
- Al ser un merge de fine-tune, puede degradar capacidades generales del modelo base no relacionadas con traduccion y tutoria.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/oxalis-ink/shamrock-0-e2b
- Modelo base: https://huggingface.co/google/gemma-4-E2B-it
- Sitio del autor: https://oxalis.ink
- Licencia CC BY-NC 4.0: https://creativecommons.org/licenses/by-nc/4.0/
- Licencia de Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
