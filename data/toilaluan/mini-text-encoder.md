# toilaluan/mini-text-encoder

## Resumen

mini-text-encoder es un codificador de texto congelado (frozen encoder) publicado por el usuario toilaluan en Hugging Face. Empaqueta el encoder de FLAN-T5-Large junto con el preámbulo de texto del checkpoint EMA del paso 580.000 del modelo Looped-DiT B/16 de SenseNova, en un único fichero safetensors en BF16. No es un modelo generativo: su función es producir representaciones de texto (embeddings contextualizados de 768 dimensiones) que alimentan a un modelo de difusión de imágenes.

El problema que resuelve es de empaquetado y portabilidad: extrae la parte textual de un pipeline de difusión (Looped-DiT) y la expone como un `AutoModel` estándar de Transformers, de modo que un desarrollador puede obtener las mismas condicionantes de texto que usa el denoiser sin tener que cargar el pipeline completo. Incluye el token de máscara aprendido, la proyección 1024→768 y los dos bloques de refinamiento de texto del modelo original.

Con 356.183.808 parámetros (aproximadamente 356 M) y un tamaño de repositorio de 0,7 GB, es un componente de tamaño medio pensado para integrarse en flujos de generación de imágenes condicionada por texto. Su relevancia es de nicho: sirve para reproducir o integrar la rama textual de Looped-DiT en entornos de investigación, no como modelo de propósito general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder T5 (FLAN-T5-Large) + proyeccion 1024→768 + dos bloques de refinamiento de texto (looped-dit) |
| Parametros totales | 356.183.808 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 256 posiciones (incluye EOS) |
| Tipos de cuantizacion | no disponible; pesos exportados en BF16 |
| Idiomas soportados | no disponible (heredados de FLAN-T5-Large, sin confirmacion en la model card) |
| Licencia | apache-2.0-and-mit (other) |
| Formato de pesos | safetensors (BF16), con codigo custom (`trust_remote_code=True`) |

## Arquitectura y entrenamiento

La arquitectura combina tres piezas. Primero, el encoder de FLAN-T5-Large, que procesa entre 1 y 256 posiciones de entrada. Segundo, una proyeccion lineal de 1024 a 768 dimensiones que adapta la salida de T5 al espacio del denoiser. Tercero, dos bloques de refinamiento de texto (el "text preamble") extraidos del checkpoint Looped-DiT B/16 de SenseNova, que atienden a la secuencia completa y contextualizan las posiciones enmascaradas.

El modelo no se ha entrenado de nuevo: es un export congelado de pesos ya existentes. El token de mascara aprendido sustituye las posiciones fuera del prompt y rellena hasta 256 posiciones antes de la proyeccion. La exportacion usa BF16 en ambas etapas, mientras que el pipeline original de muestreo ejecuta T5 en FP32 antes de convertir al dtype del denoiser, por lo que las salidas pueden diferir numericamente. La model card remite a un `validation.json` para las mediciones de esa diferencia, aunque no se detallan en la informacion disponible. No se documentan datos de entrenamiento, numero de tokens ni procesos de RLHF/DPO, al tratarse de un artefacto derivado.

## Capacidades

- Extraccion de caracteristicas de texto: devuelve `last_hidden_state` de forma `[batch, L, 768]`.
- Soporte de mascara de texto aprendida para condicionamiento incondicional (classifier-free guidance) mediante el parametro `text_mask`.
- Modo `return_full_length=True` que devuelve tensores de `[batch, 256, 768]` listos para alimentar el primer bloque conjunto texto/imagen de Looped-DiT.
- Procesamiento por lotes con padding y truncado hasta 256 posiciones.
- No realiza generacion de texto, razonamiento, codigo ni matematicas: es exclusivamente un encoder.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- Capacidades multilingues: no disponibles de forma explicita (dependen del encoder T5 subyacente).
- No incluye vision ni audio.

## Casos de uso

- Integracion en pipelines de difusion de imagenes: sustituye la carga completa de Looped-DiT cuando solo se necesita la rama textual, reduciendo el consumo de memoria y simplificando el codigo de inferencia.
- Reproduccion de investigacion en Looped-DiT: permite obtener las mismas condicionantes de texto que el denoiser original para comparar resultados con el checkpoint de referencia.
- Condicionamiento incondicional con classifier-free guidance: el parametro `text_mask` permite generar la rama incondicional sin modificar la atencion de T5, util para experimentos controlados de guiado.
- Extraccion de embeddings de 768 dimensiones para tareas de recuperacion o similitud semantica en dominios donde el espacio de Looped-DiT sea el objetivo.
- Servicio de inferencia ligero: con 356 M parametros en BF16 (aproximadamente 0,7 GB de pesos) cabe en GPU de consumo y puede desplegarse como microservicio de embeddings.
- Preprocesado por lotes de prompts: el truncado a 256 posiciones y el padding por lote permiten procesar grandes conjuntos de descripciones textuales de forma eficiente.
- Validacion de pipelines de difusion: al aislar la rama textual, facilita depurar discrepancias numericas entre el pipeline de muestreo original (FP32) y el export (BF16).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,7 GB de pesos en BF16, mas activaciones; en la practica cabe en cualquier GPU con 2 GB o mas.
- GPU recomendadas: cualquier GPU moderna; se beneficia de BF16 nativo en Ampere o posterior (A100, H100, RTX 3090, RTX 4090).
- Cabe en GPU de consumo: si, incluidas GTX 1080 Ti (sin BF16 nativo, requeriria FP16/FP32), RTX 2060, RTX 3060, RTX 4060 y superiores.
- Opciones de despliegue: Transformers con `trust_remote_code=True`; requiere PyTorch 2.6 o superior, safetensors y sentencepiece. Probado con Transformers 4.57.6 y 5.26.0. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Funcion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| toilaluan/mini-text-encoder | 356 M | 256 | Encoder de texto para Looped-DiT | apache-2.0-and-mit | Hugging Face |
| google/flan-t5-large | 780 M | 512 | Encoder-decoder generativo | Apache-2.0 | Hugging Face |
| google/t5-large | 770 M | 512 | Encoder-decoder generativo | Apache-2.0 | Hugging Face |
| sentence-transformers/all-mpnet-base-v2 | 109 M | 384 | Embeddings de frases | Apache-2.0 | Hugging Face |

La comparacion es aproximada: mini-text-encoder no es un modelo generativo ni un encoder de frases de proposito general, sino un componente especifico de un pipeline de difusion. FLAN-T5-Large es su base y ofrece generacion, pero no produce las condicionantes refinadas de Looped-DiT. all-mpnet-base-v2 es mas pequeno y orientado a similitud semantica, no a condicionar difusion.

## Limitaciones y advertencias

- No es un modelo generativo: no debe usarse para texto, codigo ni razonamiento.
- Discrepancias numericas frente al pipeline original: el export usa BF16 en ambas etapas mientras el original ejecuta T5 en FP32, por lo que las salidas pueden diferir.
- Las posiciones con mascara de atencion a cero pueden contener valores contextualizados tras el refinamiento, lo que exige cuidado al interpretar la salida.
- Contexto limitado a 256 posiciones, incluido EOS; prompts mas largos se truncan.
- Requiere `trust_remote_code=True`, lo que implica ejecutar codigo del autor del repositorio; conviene auditar el codigo antes de usarlo en produccion.
- Licencia compuesta (Apache-2.0 para FLAN-T5 y MIT para el preambulo de Looped-DiT): es necesario revisar ambos textos incluidos en el repositorio antes de un uso comercial.
- Sin descargas ni likes en el momento de la consulta y creado en 2026: madurez y soporte comunitario no contrastados.
- No se documentan sesgos, idiomas soportados ni evaluaciones de calidad; hereda los sesgos de FLAN-T5-Large sin cuantificar.
- Riesgo de alucinacion no aplica directamente al no generar texto, pero los embeddings pueden reflejar sesgos del corpus de entrenamiento original.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/toilaluan/mini-text-encoder
- Modelo base FLAN-T5-Large: https://huggingface.co/google/flan-t5-large/tree/0613663d0d48ea86ba8cb3d7a44f0f65dc596a2a
- Modelo base Looped-DiT B/16: https://huggingface.co/sensenova/Looped-DiT-B16/tree/7436a1994bc9d0d8d176525d0dad2be458fbe4df
- Repositorio de codigo Looped-DiT: https://github.com/OpenSenseNova/Looped-DiT/tree/18ad35c0e35857fd3de8ba2fa8be8e0ac27eb341
