# pldeveloper/Shan-VoxNexus-MT-0.6B-GGUF

## Resumen

Shan-VoxNexus-MT-0.6B-GGUF es una conversion cuantizada en formato GGUF de un modelo de traduccion automatica neuronal ajustado para el par de idiomas ingles ↔ shan (Birmania). El autor de la conversion es el usuario pldeveloper, y el modelo base es VoxNexus-MT-0.6B, desarrollado por VoxNexusAI. Se trata de un modelo encoder-decoder basado en la arquitectura T5Gemma 2, con 633.113.856 parametros totales y una ventana deslizante de atencion de 512 tokens.

El problema que resuelve es la traduccion de bajo recurso entre el shan, un idioma etnico de Birmania con alfabeto propio (`shn_Mymr`), y el ingles. El ajuste fino amplia el vocabulario a 130.168 tokens (frente a los 128.219 del base) e incorpora 1.947 silabas comunes del shan como tokens completos, lo que reduce la fragmentacion en un idioma con escritura compleja. La relevancia inmediata radica en que el peso en Q4_0 ocupa unos 347 MiB, lo que permite desplegarlo en hardware muy modesto, aunque con la contrapartida de que no existe soporte nativo en upstream de `llama.cpp`, Ollama ni LM Studio, y requiere un fork especifico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | T5Gemma 2, encoder-decoder (12 capas de encoder, 6 de decoder, ventana deslizante 512) |
| Parametros totales | 633.113.856 (~631 M) |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | ventana deslizante de 512 tokens en atencion |
| Tipos de cuantizacion | Q4_0 (unica disponible en el repo) |
| Idiomas soportados | shn (shan), eng (ingles), mya (birmano), tha (tailandes) |
| Licencia | VoxNexus MT Community License 1.0 + Gemma Terms of Use |
| Formato de pesos | GGUF (tokenizer `gemma4` incluido) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura T5Gemma 2 de tipo encoder-decoder, con 12 capas en el encoder y 6 en el decoder, y atencion con ventana deslizante de 512 tokens. El modelo base VoxNexus-MT-0.6B es un modelo de traduccion de 631 M de parametros. El ajuste fino se realizo en MLX sobre un conjunto local de entrenamiento ingles ↔ shan durante 1 epoca y 10.923 pasos, alcanzando una perdida de validacion de 0,612 en el paso 10.000.

La innovacion principal es la extension del vocabulario: se pasao de 128.219 a 130.168 tokens, anadiendo los control tags `<src=shn_Mymr>` y `<tgt=shn_Mymr>` y 1.947 silabas comunes del shan como tokens completos. La conversion a GGUF se hizo desde los pesos finos en BF16 a F32 y de ahi a Q4_0 con `llama-quantize --pure`, sin entrenamiento con conciencia de cuantizacion (QAT).

## Capacidades

- Traduccion automatica dirigida ingles → shan y shan → ingles, seleccionable mediante los tags de idioma de origen y destino.
- Soporte de los idiomas del modelo base: shn, eng, mya y tha (aunque la calidad de los pares distintos del par ingles-shan no esta garantizada).
- Manejo de escritura en alfabeto birmano para el shan (`shn_Mymr`).
- Traduccion de frases y parrafos cortos, limitada por la ventana de 512 tokens.
- No dispone de tool calling, function calling, razonamiento multi-paso, modo thinking ni capacidades de vision o audio.

## Casos de uso

- Traduccion de documentacion humanitaria y fuentes oficiales entre ingles y shan: el modelo traduce frases y parrafos de hasta 512 tokens, suficiente para comunicados y avisos, y el reducido tamano permite ejecutarlo en servidores sin GPU.
- Traduccion de noticias y contenido web de Birmania: con Q4_0 en ~347 MiB se puede integrar en un pipeline de scraping que traduzca titulares y cuerpo de articulos shan a ingles para analisis regional.
- Subtitulado y transcripcion asistida: en combinacion con un sistema ASR, el modelo convierte segmentos cortos de habla shan a ingles; la ventana de 512 tokens encaja con segmentos de pocas decenas de palabras.
- Atencion ciudadana en zonas de habla shan: integrado en un chat o formulario web, permite que un hablante de shan obtenga respuesta en su idioma, con despliegue en CPU como ventaja principal.
- Localizacion de aplicaciones y anuncios: traduccion de cadenas de interfaz y textos de marketing del ingles al shan, aprovechando que 1.947 silabas se representan como tokens completos.
- Investigacion linguistica de bajo recurso: el modelo, con su vocabulario extendido, sirve como base para analizar la segmentacion de silabas shan y para generar corpus paralelos adicionales.
- Traduccion de mensajes en aplicaciones de mensajeria: dado su tamano, puede ejecutarse localmente o en un unico servidor pequeno con latencia baja, para traducir conversaciones puntuales entre shan e ingles.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La unica metrica reportada es la perdida de validacion de 0,612 en el paso 10.000 durante el ajuste fino. Tampoco hay datos de BLEU, chrF ni comparaciones con otros sistemas de traduccion shan-ingles.

## Requisitos de hardware

- VRAM estimada: el archivo Q4_0 ocupa 364.171.456 bytes (~347 MiB); con overhead de ejecucion se puede estimar un consumo de memoria de entorno a 0,6-1 GB.
- GPU recomendadas: no se han publicado requisitos especificos; por tamano, el modelo cabe en cualquier GPU consumer moderna (RTX 3060, RTX 4060, RTX 4090) e incluso en GPUs integradas o en CPU. No hay datos sobre A100 o H100.
- Cabe en GPU consumer: si, en practicamente cualquier GPU con mas de 1 GB de memoria, y tambien en CPU.
- Opciones de despliegue: `voxnexus-mt.cpp` (fork especifico de VoxNexusAI con el binario `voxnexus-mt-cli`); upstream de llama.cpp, Ollama y LM Studio no soportan la arquitectura `t5gemma2`.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No hay datos de rendimiento publicados que permitan una comparacion cuantitativa con otros modelos de traduccion shan-ingles. A nivel de especificaciones:

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Shan-VoxNexus-MT-0.6B-GGUF | 631 M | 512 (sliding window) | shn, eng, mya, tha | VoxNexus MT Community 1.0 + Gemma Terms | GGUF en HF |
| VoxNexus-MT-0.6B (base) | 631 M | 512 | shn, eng, mya, tha | VoxNexus MT Community 1.0 | HF (sin cuantizacion) |
| Otros modelos de traduccion shan-ingles | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Alucinacion: no se han documentado tasas de error, pero la cuantizacion directa Q4_0 sin QAT introduce perdida de calidad respecto a los pesos finos en BF16.
- El modelo se ajusto solo para ingles ↔ shan; el resto de pares del base (mya, tha) no tienen calidad garantizada.
- La ventana de 512 tokens limita la traduccion a fragmentos cortos; no es adecuado para documentos largos sin segmentacion previa.
- No soporta upstream de llama.cpp, Ollama ni LM Studio; depende del fork voxnexus-mt.cpp.
- Restricciones de licencia: la VoxNexus MT Community License 1.0 exige que el nombre del modelo derivado contenga "VoxNexus" pero no empiece por dicha palabra, y el uso comercial debe mostrar el texto "Powered by VoxNexus". Ademas aplican los Gemma Terms of Use.
- Sesgos conocidos: no se han documentado; el corpus de entrenamiento de 10.923 pasos es pequeno y de origen local, por lo que sesgos de dominio son probables.
- El modelo esta pensado para un par de idiomas de bajo recurso; la calidad en shan no ha sido evaluada con metricas estandar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/pldeveloper/Shan-VoxNexus-MT-0.6B-GGUF
- Modelo base: https://huggingface.co/voxnexusai/VoxNexus-MT-0.6B
- Licencia: https://huggingface.co/voxnexusai/VoxNexus-MT-0.6B/blob/main/LICENSE
- Repositorio de ejecucion voxnexus-mt.cpp: https://github.com/VoxNexusAI/voxnexus-mt.cpp
