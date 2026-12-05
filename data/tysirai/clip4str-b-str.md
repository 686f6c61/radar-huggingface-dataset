# tysirai/CLIP4STR-B-STR

## Resumen

CLIP4STR-B-STR es un modelo de reconocimiento de texto en escena (scene text recognition, STR) publicado por el usuario tysirai en Hugging Face bajo el identificador `tysirai/CLIP4STR-B-STR`. Se trata de una conversión del modelo original CLIP4STR-B (backbone ViT-B/16), presentado por Zhao et al. en el artículo "CLIP4STR: A Simple Baseline for Scene Text Recognition with Pre-trained Vision-Language Model" (arXiv:2305.14014). El modelo toma una imagen de texto y devuelve la cadena de caracteres reconocida.

La arquitectura combina un codificador visual CLIP ViT-B/16 (cargado desde `openai/clip-vit-base-patch16`) con un decodificador cross-modal que predice secuencias de caracteres, siguiendo un esquema encoder-decoder. El modelo cuenta con 158.256.318 parámetros y se distribuye en formato safetensors dentro de un repositorio de 0,6 GB. Está pensado para tareas de OCR de texto en escena, no para generación de texto general.

Su relevancia radica en que ofrece una implementación empaquetada y verificada del baseline CLIP4STR en el ecosistema de TysirAI, con comprobación de fidelidad numérica frente a la implementación original (tolerancias atol y rtol iguales a 0 en la salida `text:labels`). La licencia Apache-2.0 facilita su uso comercial, aunque la procedencia de los datos de entrenamiento figura como desconocida.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder-decoder: CLIP ViT-B/16 (codificador visual) + decodificador cross-modal para reconocimiento de secuencias |
| Parametros totales | 158.256.318 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (no es un modelo de contexto textual; procesa una imagen por inferencia) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (reconoce 94 caracteres: letras en mayuscula y minuscula, digitos y puntuacion) |
| Licencia | Apache-2.0 (codigo y pesos); datos de entrenamiento: desconocida |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

CLIP4STR sigue un diseño encoder-decoder. El codificador visual es un CLIP ViT-B/16 preentrenado (parches de 16x16), cargado desde el repositorio `openai/clip-vit-base-patch16` en el commit `57c216476eefef5ab752ec549e440a49ae4ae5f3`, cuyos pesos no se copian en este repositorio sino que se referencian. El decodificador es de tipo cross-modal y genera la secuencia de caracteres a partir de las representaciones visuales. Las proyecciones de atención fusionadas del CLIP original se han separado en q, k y v durante la conversión.

El entrenamiento se realizó sobre un conjunto agregado de datasets de texto en escena: COCO-Text, RCTW17, Uber-Text, ArT, LSVT, MLT19, ReCTS, TextOCR y OpenVINO (todos en partición de train). No se especifica el número de tokens ni la composición exacta del dataset, ni si hubo fases de RLHF o DPO (no aplica en una tarea de reconocimiento). La conversión a TysirAI verifica la fidelidad de salida frente a la implementación original (VL4STR, decodificada con su `test.py` sin el adaptador de charset). Las leyendas del decodificador cross-modal se tokenizan con el tokenizador lento de CLIP de `openai/clip-vit-base-patch16`.

## Capacidades

- Reconocimiento de texto en escena (STR) a partir de imágenes: devuelve la cadena de caracteres contenida en la imagen.
- Predicción de 94 caracteres: letras en mayúscula y minúscula, dígitos y signos de puntuación.
- Protocolo de evaluación que compara palabras en minúscula y sin puntuación.
- No soporta tool calling ni function calling.
- No soporta razonamiento multi-paso ni comportamiento de agente.
- No dispone de capacidades multilingües declaradas; el conjunto de caracteres es latino básico.
- No dispone de modo thinking, visión general, audio ni otras modalidades más allá de la entrada de imagen para OCR.

## Casos de uso

- Digitalización de documentos escaneados: el modelo recibe la imagen de un recorte de texto y devuelve la cadena reconocida, adecuado para pipelines de OCR en facturas, formularios y tickets.
- Lectura de señales y rótulos en fotografías: útil en aplicaciones de accesibilidad que convierten texto de carteles o paneles en texto legible por máquina.
- Extracción de matrículas y placas identificativas: con el conjunto de 94 caracteres (letras, dígitos y puntuación) puede reconocer cadenas alfanuméricas cortas en imágenes de vehículos o equipos.
- Indexación de imágenes con texto: permite generar metadatos textuales de imágenes de un catálogo para búsqueda posterior, procesando cada imagen de forma independiente.
- Preprocesado en pipelines de visión documental: como etapa de reconocimiento dentro de un sistema mayor que detecte primero las regiones de texto y luego las pase al modelo.
- Automatización de la entrada de datos en entornos logísticos: lectura de etiquetas de paquetes y albaranes para reducir la transcripción manual, dado el bajo coste computacional de un modelo de 158 M de parámetros.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con 158,3 M de parámetros en fp32, el peso ronda los 0,63 GB; en fp16, unos 0,32 GB. El repositorio ocupa 0,6 GB en safetensors.
- GPU recomendadas: cualquier GPU con al menos 1-2 GB de VRAM libre; una RTX 3060, RTX 4090, A100 o H100 son sobradas para este modelo.
- Cabe en GPU de consumo: sí, en cualquier GPU consumer moderna (GTX 1060 6 GB en adelante) e incluso en CPU para volúmenes moderados.
- Opciones de despliegue: el modelo se carga mediante la librería `tysirai` (`tysirai.load("hf://tysirai/CLIP4STR-B-STR@v1")`); no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI, que no aplican a esta tarea de OCR.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| tysirai/CLIP4STR-B-STR | 158,3 M | no aplica | STR (reconocimiento de texto en escena) | Apache-2.0 | Hugging Face (TysirAI) |
| CLIP4STR original (VamosC) | no disponible | no aplica | STR | no disponible | GitHub releases (checkpoint .ckpt) |
| CLIP ViT-B/16 (openai) | no disponible | no aplica | Vision-language (zero-shot) | MIT | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- Riesgo de alucinación: como todo modelo de reconocimiento, puede producir caracteres incorrectos o inventar texto cuando la imagen es borrosa, tiene baja resolución o iluminación adversa.
- Sesgos conocidos: el conjunto de caracteres se limita a 94 símbolos latinos; no reconoce alfabetos no latinos (cirílico, árabe, CJK, etc.) salvo que estén mapeados a esos 94 caracteres.
- Limitaciones de contexto o idioma: no es un modelo generativo de texto ni conversacional; su uso fuera de la tarea STR no está soportado.
- Restricciones de licencia: código y pesos bajo Apache-2.0 permiten uso comercial, pero la licencia de los datos de entrenamiento figura como desconocida, lo que puede implicar riesgos legales en producción.
- El tokenizador de CLIP se carga desde un repositorio cuyo Hub no declara licencia; el código de CLIP original es MIT.
- Modelo con 0 descargas y 0 likes en el momento de la consulta: no hay evidencia de uso en producción ni validación comunitaria.
- La fidelidad se ha comprobado solo frente a la implementación original con tolerancias cero en la salida; no se documentan pruebas en dominios distintos a los de entrenamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tysirai/CLIP4STR-B-STR
- Paper: https://arxiv.org/abs/2305.14014
- Código original: https://github.com/VamosC/CLIP4STR
- Pesos originales: https://github.com/VamosC/CLIP4STR/releases/download/1.0.0/clip4str_base16x16_d70bde1f2d.ckpt
- CLIP ViT-B/16 en Hugging Face: https://huggingface.co/openai/clip-vit-base-patch16
