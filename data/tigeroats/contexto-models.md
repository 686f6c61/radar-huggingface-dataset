# Tigeroats/contexto-models

## Resumen

Contexto models es un conjunto de artefactos de ajuste fino (un adaptador LoRA y un modelo destilado) publicados por el usuario Tigeroats en Hugging Face para alimentar Contexto, una aplicacion de traduccion offline y consciente del contexto entre ingles, arabe (arabe estandar moderno y egipcio) y espanol (de Espana y de Latinoamerica). El proyecto se apoya en la familia Hy-MT3 de Tencent, concretamente en los modelos tencent/Hy-MT3-7B y tencent/Hy-MT3-1.8B, ambos especializados en traduccion automatica.

El repositorio no contiene un modelo unico, sino dos piezas complementarias: un adaptador LoRA de 84 MB para el modelo de 7B que se activa solo cuando el arabe egipcio es el idioma de origen o destino, y una version destilada del modelo de 1.8B en cuantizacion Q8_0 (1.9 GB) obtenida a partir del 7B con el adaptador egipcio. El modelo de 7B en si no se redistribuye aqui: se usa el GGUF oficial tencent/Hy-MT3-7B-GGUF en cuantizacion Q4_K_M.

Su relevancia radica en que cubre un hueco poco atendido: la traduccion entre arabe egipcio coloquial y espanol con instrucciones de contexto y presets, ejecutable de forma totalmente local con llama.cpp. El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y el tamano total del repo es de 0,1 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de la familia Hy-MT3 de Tencent); adaptador LoRA sobre el modelo base y modelo destilado a partir de el |
| Parametros totales | No disponible para los artefactos del repo; el modelo base de referencia es Hy-MT3-7B (7B) y Hy-MT3-1.8B (1,8B) |
| Parametros activos | No disponible (no se indica que los modelos base sean MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF Q8_0 para el modelo destilado de 1.8B; el 7B se usa en Q4_K_M (GGUF oficial de Tencent); LoRA en GGUF |
| Idiomas soportados | Ingles (en), espanol (es), arabe (ar) y arabe egipcio (arz) |
| Licencia | Mixta ("other", license_name: mixed); modelos base Apache-2.0; adaptador egipcio restringido a uso de investigacion y academico |
| Formato de pesos | GGUF (compatible con llama.cpp) |

## Arquitectura y entrenamiento

Los artefactos se construyen sobre la familia Hy-MT3 de Tencent, orientada a traduccion automatica. El adaptador egipcio (`egypt-lora.gguf`) se entreno con QLoRA sobre pares humanos de arabe egipcio-ingles procedentes de ArzEn-MultiGenre y del corpus MADAR (variedad de El Cairo); el lado espanol se obtuvo traduciendo la parte humana en ingles. Se anadieron 5.500 ejemplos de "replay" con salidas del propio modelo base para preservar el funcionamiento de los presets y de las instrucciones de contexto. El adaptador se aplica unicamente cuando el arabe egipcio es el idioma de origen o de destino.

El modelo destilado de 1.8B (`Hy-MT3-1.8B-contexto-Q8_0.gguf`) se genero a partir de 3.655 frases fuente naturales escritas por Gemma 4 12B (espanol de nueve regiones, ingles de EE. UU. y Reino Unido, arabe estandar moderno y diez registros). Hy-MT3-7B con el adaptador egipcio tradujo 12.255 peticiones, de las cuales 12.152 pasaron los controles de salida y se usaron para entrenar un LoRA (r=32) sobre el 1.8B en bf16 durante una epoca. El resultado se fusiono y se cuantizo a Q8_0. No se documentan innovaciones tecnicas adicionales como decodificacion especulativa o atencion lineal.

## Capacidades

- Traduccion automatica entre ingles, espanol, arabe estandar moderno y arabe egipcio, en ambos sentidos.
- Traduccion consciente del contexto: el modelo acepta presets e instrucciones de contexto que guian el registro y las variantes regionales.
- Cobertura de variantes regionales: espanol de Espana y de Latinoamerica, arabe estandar moderno y arabe egipcio.
- Ejecucion local y offline mediante llama.cpp, con verificacion de integridad por SHA-256 en la aplicacion Contexto.
- Uso del adaptador LoRA condicionado al idioma: se activa solo cuando el arabe egipcio interviene como origen o destino.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, vision, audio ni modo de razonamiento extendido.

## Casos de uso

- Traduccion local de documentos entre arabe egipcio y espanol: el adaptador LoRA se aplica cuando el texto de entrada o de salida es arabe egipcio, mejorando el chrF++ de 39,8 a 46,6 en egipcio-ingles y de 42,6 a 45,8 en egipcio-espanol sobre el conjunto de evaluacion.
- Aplicacion de traduccion offline para dispositivos sin conexion: el modelo destilado de 1.8B en Q8_0 (1,9 GB) cabe en equipos de gama media y se ejecuta con llama.cpp sin depender de servicios en la nube.
- Localizacion de contenidos para mercados hispanohablantes y arabofonos: el modelo cubre espanol de Espana y Latinoamerica y arabe estandar y egipcio, lo que permite adaptar registro y variante regional mediante presets.
- Traduccion de conversaciones y material coloquial egipcio: el adaptador se entreno con pares humanos de ArzEn-MultiGenre y MADAR (Cairo), adecuado para texto informal y dialectal.
- Integracion en pipelines de investigacion sobre traduccion: el repositorio expone los SHA-256 de cada artefacto y usa formatos GGUF y LoRA estandar, lo que facilita la reproducibilidad en entornos academicos.
- Prototipado de asistentes multilingues con contexto: las instrucciones de contexto y los presets permiten controlar el estilo de traduccion, aunque el modelo no ofrece tool calling ni razonamiento multi-paso.

## Benchmarks y rendimiento

| Evaluacion | Base | Con adaptador egipcio |
|---|---|---|
| Egipcio -> ingles (chrF++, 500 frases held-out) | 39,8 | 46,6 |
| Egipcio -> espanol (chrF++, 500 frases held-out) | 42,6 | 45,8 |
| Espanol -> egipcio (chrF++, 500 frases held-out) | 30,7 | 31,6 |

Para el modelo destilado de 1.8B, sobre un conjunto de 118 salidas espanol -> ingles/arabe, el autor indica que es mejor que el 1.8B original en unas 30 salidas y peor en unas 12, y que sigue siendo claramente inferior al modelo de 7B. No se publican resultados de MMLU, HumanEval, GSM8K ni otros benchmarks generales en la informacion disponible.

## Requisitos de hardware

- Modelo de 7B en Q4_K_M: el tamano del archivo GGUF no se indica en la informacion disponible; el adaptador LoRA ocupa 84 MB adicionales.
- Modelo destilado de 1.8B en Q8_0: archivo de 1,9 GB, apto para GPU de consumo con al menos unos 3-4 GB de VRAM libres, aunque la cifra exacta no esta publicada.
- GPU recomendadas: no disponibles en la informacion proporcionada; por tamano, el 1.8B Q8_0 es viable en GPU de consumo tipo RTX 3060/4060 y el 7B Q4_K_M requiere GPU de gama alta o mas VRAM.
- Despliegue: llama.cpp, en concreto `llama-server -m Hy-MT3-7B-Q4_K_M.gguf --lora egypt-lora.gguf` para el 7B con adaptador. No se mencionan vLLM, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Contexto models (adaptador + destilado) | 1,8B destilado; LoRA sobre 7B | No disponible | Traduccion en/es/ar/arz con contexto | Mixta; adaptador solo para investigacion | Hugging Face (0 descargas) |
| tencent/Hy-MT3-7B (base) | 7B | No disponible | Traduccion automatica | Apache-2.0 | Hugging Face (GGUF oficial) |
| tencent/Hy-MT3-1.8B (base) | 1,8B | No disponible | Traduccion automatica | Apache-2.0 | Hugging Face |

No se dispone de datos de benchmarks ni de contexto para comparar con otras familias de traduccion (por ejemplo, NLLB o M2M-100); no disponibles en la informacion proporcionada.

## Limitaciones y advertencias

- El adaptador egipcio esta restringido a uso de investigacion y academico porque el corpus MADAR solo permite ese uso; no es apto para explotacion comercial directa.
- La licencia del repositorio es mixta ("other", license_name: mixed), con condiciones distintas para cada artefacto; conviene revisar cada componente antes de integrarlo en produccion.
- El modelo destilado de 1.8B es claramente inferior al de 7B segun el propio autor, con aproximadamente 12 salidas peores frente a 30 mejores en el conjunto de evaluacion de 118 casos.
- No hay datos publicados de longitud de contexto, parametros exactos de los artefactos ni latencias, lo que limita la planificacion de despliegue.
- La cobertura linguistica se limita a ingles, espanol, arabe estandar y arabe egipcio; no se documenta soporte para otras variedades de arabe ni otros idiomas.
- Riesgo de alucinacion y sesgos: no se documentan en la informacion disponible; al tratarse de un modelo de traduccion, la fidelidad depende de los presets y del contexto proporcionado.
- El repositorio registra 0 descargas y 0 likes, por lo que no hay evidencia de uso en produccion ni de validacion comunitaria.
- El alcance del recuento de parametros no esta verificado; no se debe inferir tamano de pesos ni VRAM a partir de el.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Tigeroats/contexto-models
- Modelo base tencent/Hy-MT3-7B: https://huggingface.co/tencent/Hy-MT3-7B
- Modelo base tencent/Hy-MT3-1.8B: https://huggingface.co/tencent/Hy-MT3-1.8B
- GGUF oficial del modelo base: https://huggingface.co/tencent/Hy-MT3-7B-GGUF
- No se han encontrado otros enlaces (papers, blogs, repos o demos) en la informacion disponible.
