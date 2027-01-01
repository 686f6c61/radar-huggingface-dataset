# Tiendat88/LMT-60-4B-mlx-8bit

## Resumen

LMT-60-4B MLX 8-bit es una cuantizacion comunitaria en 8 bits del modelo NiuTrans/LMT-60-4B, un modelo de traduccion automatica neuronal construido sobre arquitectura Qwen3 y publicado con la etiqueta de pipeline `translation`. El repositorio lo mantiene el usuario Tiendat88 y no tiene vinculo con los autores originales del modelo base. El artefacto esta empaquetado en formato MLX y safetensors para su ejecucion en Mac con chip Apple mediante la libreria `mlx-lm`, con un tamano de repositorio de 4,3 GB (4,27 GB segun la model card).

El modelo base cubre 60 direcciones de traduccion y declara soporte para 62 idiomas, incluyendo ingles, chino, espanol, arabe, coreano, hindi y varios idiomas de bajos recursos como bo (tibetano), ug (uigur), yue (cantonés) o mvf (mongol periferico). Su relevancia practica reside en que permite ejecutar un traductor multilingue de tamano medio en hardware Apple sin GPU dedicada, manteniendo una deriva muy baja respecto al modelo original: perplejidad de 15,16 frente a 15,15 del original y una coincidencia top-1 del 96,8% en 13.797 tokens de vietnamita del conjunto FLEURS.

La informacion disponible es limitada: procede de los metadatos de Hugging Face y de una model card breve en vietnamita e ingles. No se publican detalles de arquitectura interna, contexto, datos de entrenamiento ni benchmarks de calidad de traduccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3 (segun etiqueta del repositorio); detalles internos no disponibles |
| Parametros totales | no disponible (el ID sugiere ~4B, sin verificar) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 8 bits en formato MLX; existe tambien una variante comunitaria de 6 bits |
| Idiomas soportados | 62: en, zh, ar, es, de, fr, it, ja, nl, pl, pt, ru, tr, bg, bn, cs, da, el, fa, fi, hi, hu, id, ko, nb, ro, sk, sv, th, uk, vi, am, az, bo, he, hr, hy, is, jv, ka, kk, km, ky, lo, mvf, mr, ms, my, ne, ps, si, sw, ta, te, tg, tl, ug, ur, uz, yue |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors en formato MLX; tamano del repo 4,3 GB |

## Arquitectura y entrenamiento

La model card solo indica que el modelo deriva de NiuTrans/LMT-60-4B y que este se etiqueta como `qwen3`, por lo que cabe inferir una arquitectura transformer basada en Qwen3, sin que se haya confirmado en la informacion disponible el numero de capas, dimensiones ocultas, mecanismo de atencion ni contexto maximo. Se desconoce si el modelo emplea atencion lineal, decodificacion especulativa u otras optimizaciones.

Respecto al procesamiento de cuantizacion, hai datos concretos: la version de 8 bits ocupa 4,27 GB frente a 8,82 GB del original, y fue evaluada sobre 13.797 tokens de texto en vietnamita extraidos del conjunto de test FLEURS. El resultado es una perplejidad de 15,16 frente a 15,15 del original, una divergencia KL de 0,0028 y una coincidencia top-1 del 96,8%. La variante de 6 bits, para comparar, sube a perplejidad 15,42, KL 0,0151 y 93,8% de coincidencia top-1. Estos numeros miden la deriva de la cuantizacion frente al original, no la calidad final de la traduccion, y solo se han medido en vietnamita. No se especifican los datos de entrenamiento del modelo original (tokens, composicion, uso de RLHF o DPO).

## Capacidades

- Traduccion automatica multilingue en 62 idiomas y, segun el autor original, 60 direcciones de traduccion.
- Idiomas de altos recursos (en, zh, es, de, fr, ja, ko, ru, ar) y de bajos recursos (bo, ug, yue, mvf, lo, km, my, ne, si, tg, ky, kk).
- Interfaz conversacional mediante plantilla de chat (`apply_chat_template` con rol de usuario), lo que permite formular la peticion de traduccion como una instruccion.
- Generacion autoregresiva con `mlx_lm.generate` y parametro `max_tokens`.
- Carga programatica en Python con `mlx_lm.load`.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, vision, audio ni modo de razonamiento explicito (etiquetas think).

## Casos de uso

- Traduccion de documentacion tecnica en entornos macOS: un desarrollador puede convertir manuales, comentarios de codigo o notas de version entre ingles, chino, espanol y otros idiomas de forma local con `mlx-lm`, sin depender de APIs externas y con pesos de 4,27 GB en disco.
- Localizacion de aplicaciones en 60 direcciones lingueisticas: el soporte de idiomas de bajos recursos (bo, ug, yue, am, km) permite cubrir mercados que los modelos comerciales grandes suelen dejar sin traducir, mediante lotes de cadenas en formato JSON o TSV procesados con el modelo.
- Asistencia a la traduccion en equipos de investigacion linguistico: el modelo puede servir de sistema base para traduccion de corpus y estudios comparativos en FLEURS u otros conjuntos, con la ventaja de ser reproducible en un portatil Apple.
- Procesamiento por lotes de correos y tickets de soporte multilingues: al ser desplegable en local, se puede integrar en un script que lea tablas de texto y traduzca al idioma del agente sin enviar datos a la nube, lo que ayuda con requisitos de confidencialidad.
- Traduccion de contenido editorial y de marketing en varios idiomas europeos (es, de, fr, it, nl, pl, pt, sv, da, el): la arquitectura Qwen3 suele ofrecer un registro limpio en estos idiomas, y la licencia Apache 2.0 permite uso comercial.
- Prototipado rapido de traduccion en entornos sin GPU dedicada: cualquier Mac con chip Apple puede ejecutar el modelo con `pip install mlx-lm`, lo que reduce la barrera para probar sistematicas de traduccion antes de desplegar en servidor.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad de traduccion (BLEU, COMET, chrF) en la informacion disponible. La model card solo aporta metricas de fidelidad de la cuantizacion respecto al original en vietnamita:

| Metrica | Original (8,82 GB) | 8-bit (4,27 GB) | 6-bit (3,27 GB) |
|---|---|---|---|
| Perplejidad | 15,15 | 15,16 | 15,42 |
| Divergencia KL | – | 0,0028 | 0,0151 |
| Coincidencia top-1 | – | 96,8% | 93,8% |

Evaluado sobre 13.797 tokens de vietnamita del conjunto de test FLEURS. No se han publicado medidas para otros idiomas ni datos de calidad de traduccion.

## Requisitos de hardware

- Tamano en disco: 4,27 GB de pesos en formato MLX de 8 bits (repo de 4,3 GB).
- Memoria unificada de Mac: la model card esta orientada a Mac con chip Apple; no se indica una cifra minima de memoria unificada. Como referencia de dimension, el original ocupa 8,82 GB y la version de 6 bits, 3,27 GB; los pesos de 4,27 GB deberian encajar con holgura en Mac de 16 GB de memoria unificada, aunque el dato no esta confirmado por el autor.
- GPU recomendadas: no disponibles. La libreria `mlx-lm` esta disenada para Apple silicon (M1/M2/M3/M4) con Metal; no se documenta soporte para A100, H100 ni RTX 4090.
- Compatibilidad con GPU de consumo: no documentada; el formato MLX no es portable a CUDA sin reconversion.
- Opciones de despliegue: exclusivamente `mlx-lm` segun la model card (no se menciona vLLM, llama.cpp, Ollama ni TGI). Existe una variante de 6 bits para equipos con menos memoria.
- Latencia y throughput: no disponibles. No se ha publicado ninguna medicion de velocidad de generacion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Observaciones |
|---|---|---|---|---|---|
| LMT-60-4B MLX 8-bit (este) | no disponible (~4B segun ID) | no disponible | MLX, safetensors | apache-2.0 | Conversion comunitaria solo para Apple silicon |
| NiuTrans/LMT-60-4B | no disponible (~4B) | no disponible | pesos originales | apache-2.0 | Modelo base sin cuantizar, 8,82 GB |
| LMT-60-4B MLX 6-bit | no disponible (~4B) | no disponible | MLX, safetensors | apache-2.0 | Conversion comunitaria de 3,27 GB, perplejidad 15,42 en vietnamita |

Alternativas de la misma categoria (traduccion multifamiliar de tamano medio, como NLLB-200 o M2M-100) no estan documentadas en la informacion proporcionada, por lo que no se puede establecer una comparativa de rendimiento con ellas.

## Limitaciones y advertencias

- La cuantizacion introduce deriva: perplejidad 15,16 frente a 15,15 del original y 96,8% de coincidencia top-1 en vietnamita; no se ha medido la deriva en los otros 61 idiomas.
- Es una conversion comunitaria no afiliada a los autores de NiuTrans, sin revisión oficial ni garantia de mantenimiento.
- No se dispone de datos de arquitectura (capas, contexto, atencion), por lo que no se puede descartar una longitud de contexto corta que limite la traduccion de documentos largos.
- No hay benchmarks de calidad de traduccion (BLEU, COMET, chrF) publicados; la calidad se presume heredada del modelo base, pero no se ha verificado.
- No hay datos sobre sesgos linguisticos, alucinaciones ni comportamiento en dominios especializados (juridico, medico, tecnico).
- El formato MLX solo es ejecutable en Apple silicon; desplegarlo en servidores Linux con GPU requiere reconvertir el modelo base.
- Licencia Apache 2.0 heredada del original, compatible con uso comercial, pero conviene consultar la model card del modelo base para condiciones adicionales de citacion.
- Tendencia a inventar traducciones plausibles en idiomas de bajos recursos con pocos datos (bo, ug, yue, mvf), como suele ocurrir en modelos multilingues de este tamano; se recomienda revision humana.

## Enlaces

- Repositorio de la cuantizacion: https://huggingface.co/Tiendat88/LMT-60-4B-mlx-8bit
- Modelo base: https://huggingface.co/NiuTrans/LMT-60-4B
- Variante de 6 bits: https://huggingface.co/Tiendat88/LMT-60-4B-mlx-6bit
- Libreria de inferencia: https://github.com/ml-explore/mlx-lm
- Conjunto de evaluacion FLEURS: no disponible (referenciado en la model card sin enlace)
- Paper, blog y demo: no disponibles en la informacion proporcionada
