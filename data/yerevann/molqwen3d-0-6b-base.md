# yerevann/MolQwen3D-0.6B-Base

## Resumen

MolQwen3D-0.6B-Base es un modelo generativo autorregresivo de conformeros moleculares 3D desarrollado por YerevaNN, inicializado a partir de Qwen/Qwen3-0.6B y entrenado sobre un corpus mixto de 189,8 millones de conformeros procedentes de 19 fuentes heterogeneas (GEOM, ChEMBL3D, ZINC, PubChem3D, complejos proteina-ligando Flowr.root y conjuntos DFT, entre otras). El modelo resuelve el problema de generar geometrias 3D realistas de moleculas a partir de su SMILES canónico, un paso critico en quimioinformatica y diseno de farmacos.

La propuesta tecnica clave es el uso de CoordToken, un tokenizador de geometria congelado que asigna un codigo de 12 bits por atomo pesado e intercala esos codigos con los tokens del SMILES, de forma que el modelo de lenguaje genera directamente una secuencia que codifica la conformacion tridimensional. Con 596 millones de parametros, el modelo cabe en GPUs de consumo y sirve tanto para generacion directa como checkpoint base para ajuste supervisado en dominios quimicos especificos. Es relevante ahora porque demuestra que un transformer de lenguaje pequeno puede abordar generacion 3D molecular de forma unificada sin arquitecturas especificas de grafos o difusion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer autorregresivo (Qwen3) con tokenizador de geometria CoordToken |
| Parametros totales | 596.049.920 (aprox. 0,6B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos en safetensors; compatible con cuantizacion generica de llama.cpp, pero no documentada por el autor) |
| Idiomas soportados | No disponibles |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors |
| Modelo base | Qwen/Qwen3-0.6B |
| Tokenizador de geometria | CoordToken (`yerevann/CoordToken`, `full/model.pt`, congelado, 2 epocas) |
| Fecha de creacion | 2026-12-31 |
| Tamano del repositorio | 1,2 GB |
| Regimen de entrenamiento | Pretraining 2 epocas sobre 189,8M conformeros; sin ajuste en GEOM-DRUGS |

## Arquitectura y entrenamiento

La arquitectura es un transformer denso autorregresivo de la familia Qwen3, de 596 millones de parametros, utilizado como backbone de lenguaje. Sobre el se acopla el tokenizador CoordToken, un codificador de geometria congelado que representa cada atomo pesado mediante un codigo de 12 bits que se intercala entre los tokens del SMILES. El formato de secuencia es `atom12_reg1_prefix_v1`: un codigo de registro molecular de 12 bits al inicio, seguido de los tokens del SMILES con un codigo de 12 bits por atomo pesado. La generacion se hace con decodificacion autorregresiva estandar y la reconstruccion a coordenadas cartesianas 3D se realiza pasando la secuencia por el decodificador congelado de CoordToken.

El entrenamiento consistio en 2 epocas de pretraining sobre el corpus mixto de 189,8 millones de conformeros (`FilyaGeikyan/CoordToken-data`), que abarca 19 fuentes: complejos proteina-ligando Flowr.root, ChEMBL3D, GEOM, nabla^2 DFT, ZINC y PubChem3D, entre otras. Este checkpoint no fue ajustado en GEOM-DRUGS; el autor publica por separado una variante ajustada 5 epocas en ese conjunto (`yerevann/MolQwen3D-0.6B-GEOM-DRUGS`). No se documenta en la informacion disponible el uso de RLHF, DPO, RLVR ni decodificacion especulativa.

## Capacidades

- Generacion de conformeros moleculares 3D a partir de SMILES canónico, en formato de secuencia CoordToken.
- Representacion intercalada de geometria: un codigo de 12 bits por atomo pesado mas un codigo de registro molecular, emitidos de forma autorregresiva.
- Reconstruccion a coordenadas cartesianas mediante el decodificador congelado de CoordToken.
- Capacidad de condicionamiento por SMILES y produccion de secuencias de geometria compatibles con validacion PoseBusters.
- Capacidades generales de transformer de lenguaje heredadas de Qwen3-0.6B (generacion de texto, razonamiento basico), no evaluadas especificamente en esta ficha.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Capacidades especiales: tokenizacion de geometria 3D mediante CoordToken; no se documentan modos de pensamiento, vision ni audio.

## Casos de uso

- Generacion de conformeros para cribado virtual: dado el SMILES de una molecula candidata, el modelo emite una secuencia CoordToken que se decodifica a coordenadas 3D para alimentar dockings o calculos de energia; es adecuado porque el modelo fue entrenado en espacios quimicos muy diversos (ChEMBL3D, ZINC, PubChem3D).
- Mediane la secuencia generada y el decodificador de CoordToken, un pipeline puede convertir SMILES a estructuras 3D de forma end-to-end, sin necesidad de grafos ni modelos de difusion, gracias al formato `[SMILES]...[/SMILES]` como entrada y `[CONFORMER]...[/CONFORMER]` como salida.
- Ajuste supervisado en dominios especificos: al ser un checkpoint base pretrain-only, se puede afinar con conjuntos propietarios de conformeros (por ejemplo, series de farmacos o compuestos de una empresa) sin volver a entrenar el tokenizador.
- Analisis de calidad de conformaciones: los codigos de 12 bits por atomo permiten inspeccionar la geometria generada y validarla con PoseBusters (90,26% de validez en 12 comprobaciones), util para filtrar conformeros en pipelines automaticos.
- Generacion de moleculas de ligandos en complejos proteina-ligando: el corpus de entrenamiento incluye complejos Flowr.root, por lo que el modelo puede usarse como base para trabajos de diseno de ligandos en presencia de proteina.
- Evaluacion comparativa de modelos generativos 3D: usar este checkpoint junto con la variante ajustada en GEOM-DRUGS permite comparar el efecto del pretraining masivo frente al ajuste especializado, en un marco reproducible.
- Experimentacion con arquitecturas de tokenizacion 3D: como ejemplo de uso de un tokenizador de geometria congelado sobre un transformer de lenguaje, util para investigacion en representacion de moleculas.

## Benchmarks y rendimiento

Resultados publicados por el autor en el conjunto de prueba de 1.000 moleculas de GEOM-DRUGS (checkpoint base, sin ajuste en GEOM-DRUGS):

| Metrica | Valor |
|---|---|
| COV-R (0,75 Å) | 61,0% |
| COV-P (0,75 Å) | 43,8% |
| MAT-R | 0,70 Å |
| MAT-P | 0,90 Å |
| PoseBusters Validity (12 comprobaciones) | 90,26% |

No se han publicado resultados de benchmarks comparativos con otros modelos (por ejemplo, MMLU, HumanEval o GSM8K) en la informacion disponible. El autor referencia una variante ajustada en GEOM-DRUGS, pero no se incluyen sus metricas en esta ficha.

## Requisitos de hardware

- VRAM estimada: el modelo tiene 596M parametros en safetensors FP16/BF16, lo que requiere aproximadamente 1,2-1,5 GB de VRAM para pesos, mas el decodificador CoordToken congelado y el espacio de caché KV. Con cuantizacion a 8 bits serian unos 0,6 GB y a 4 bits unos 0,3-0,4 GB; no se documentan formatos de cuantizacion especificos ni sus impactos.
- GPU recomendadas: cualquier GPU moderna con al menos 4-8 GB de VRAM es suficiente; funciona en RTX 4090, RTX 3090, A100, H100 y GPUs de consumo como RTX 4060 o incluso integradas con cuantizacion.
- Cabe en GPU de consumo: si, practicamente en cualquier GPU de consumo con 4 GB o mas de VRAM en FP16, y en modelos con cuantizacion en GPUs de menor memoria.
- Opciones de despliegue: tan solo se documenta el pipeline propio de `YerevaNN/3DMolGen` con el decodificador de CoordToken. No se especifica compatibilidad con vLLM, llama.cpp, Ollama o TGI, aunque al ser un transformer Qwen3 podria adaptarse con conversiones no oficiales.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No se dispone de comparativas directas publicadas en la informacion proporcionada. Los modelos comparables de la categoria de generacion de conformeros 3D (por ejemplo, enfoques de difusion o grafos para conformeros) no aparecen con datos en la documentacion disponible. La unica comparacion interna disponible es entre este checkpoint base y la variante `yerevann/MolQwen3D-0.6B-GEOM-DRUGS`, ajustada durante 5 epocas en GEOM-DRUGS. Por tanto, la comparativa con modelos de la misma categoria se considera no disponible.

## Limitaciones y advertencias

- Sesgos: el modelo se entreno sobre 19 fuentes quimicas publicas (ChEMBL3D, ZINC, PubChem3D, GEOM, Flowr.root, DFT); la distribucion quimica del corpus condiciona validamente las conformaciones hacia tipos de moleculas representados en esas fuentes.
- Riesgo de alucinacion: al ser un modelo autorregresivo, puede generar secuencias CoordToken que no se correspondan con una geometria quimicamente valida; se recomienda validar con PoseBusters (el propio benchmark reporta 90,26% de validez) y con comprobaciones de valencia.
- Limitaciones de contexto o idioma: no se documenta la longitud de contexto maxima ni los idiomas soportados; el modelo es de proposito especifico para SMILES y secuencias CoordToken, no para texto general de alta calidad.
- Restricciones de licencia: licencia Apache-2.0, por lo que se permite uso comercial y modificacion; no obstante, debe revisarse la licencia del tokenizador CoordToken (`yerevann/CoordToken`) y del corpus de entrenamiento, que no se documenta en la informacion disponible.
- Caveats para produccion: el checkpoint no ha sido ajustado en GEOM-DRUGS (para eso esta la variante especifica), de modo que su rendimiento en dominios muy concretos puede ser inferior. El decoder es obligatorio para obtener coordenadas 3D y es un componente separado congelado de CoordToken. No se documentan formatos de cuantizacion ni soporte de servidores de inferencia estandar, lo que exige construir el pipeline con el codigo propio del autor.
- Requiere un paso de decodificacion con el modelo congelado CoordToken; no genera coordenadas cartesianas directamente.
- La informacion disponible indica 0 descargas y 0 likes en el Hub, y la fecha de creacion es el 31 de diciembre de 2026; no hay evidencia de adopcion ni de mantenimiento.

## Enlaces

- Pagina del modelo en Hugging Face: https://huggingface.co/yerevann/MolQwen3D-0.6B-Base
- Tokenizador de geometria CoordToken: https://huggingface.co/yerevann/CoordToken
- Codigo de entrenamiento y generacion: https://github.com/YerevaNN/3DMolGen
- Codigo del tokenizador: https://github.com/YerevaNN/CoordToken
- Corpus de entrenamiento (189,8M conformeros): https://huggingface.co/datasets/FilyaGeikyan/CoordToken-data
- Variante ajustada en GEOM-DRUGS: https://huggingface.co/yerevann/MolQwen3D-0.6B-GEOM-DRUGS
- Citacion: CoordToken: Tokenization of 3D Molecules for Autoregressive Generation (Filya Geikyan, Vladimir Tarasov, Menua Bedrosian, Narek Abelyan, Hrant Khachatrian, YerevaNN); el enlace arXiv se publicara segun el autor.
