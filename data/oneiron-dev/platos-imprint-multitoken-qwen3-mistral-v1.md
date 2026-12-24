# oneiron-dev/platos-imprint-multitoken-qwen3-mistral-v1

## Resumen

`oneiron-dev/platos-imprint-multitoken-qwen3-mistral-v1` es un conjunto de ediciones de pesos («imprint») que transfiere 42 hechos multi-palabra desde Qwen3 8B Base a Mistral 7B v0.1 sin entrenamiento, sin pasos de gradiente y sin LoRA. Lo publica el usuario `oneiron-dev` como lanzamiento de investigación centrado en interpretabilidad mecanística, transferencia entre modelos (cross-model transfer), edición de modelos y «blind erasure» (borrado ciego de las ediciones).

El problema que aborda es conocido en edición de conocimiento: las técnicas de edición de pesos funcionan razonablemente cuando la respuesta es un único token, pero derivan cuando la respuesta ocupa varios tokens (por ejemplo, «Rio de Janeiro»). Este release escribe la cadena completa de tokens directamente en los pesos de Mistral 7B, de modo que Qwen puede descargarse después y Mistral conserva el hecho. Según el autor, en 68 reformulaciones no vistas con respuestas de tres o más tokens, la precisión pasa del 35,3 % al 97,1 %.

Es relevante ahora porque documenta un resultado poco habitual —transferencia de hechos multi-token entre arquitecturas distintas sin optimización— y porque incluye un mecanismo de reversión: las 42 ediciones se pueden retirar sin copia de seguridad de los pesos originales. No es un modelo conversacional: es un parche de pesos sobre Mistral 7B v0.1.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Mistral 7B v0.1 como modelo receptor; Qwen3 8B Base como donante) |
| Parametros totales | 7B en el modelo receptor (Mistral 7B v0.1); el repositorio no contiene pesos completos (0,1 GB) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada de Mistral 7B v0.1) |
| Tipos de cuantizacion | no disponible (las ediciones se aplican sobre pesos en PyTorch/Transformers) |
| Idiomas soportados | no disponibles; el autor indica que la evaluacion cubre solo respuestas de entidades en ingles |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (ediciones y archivos de borrado; bundle de 13 capas con factorizacion QR) |
| Modelos base | Qwen/Qwen3-8B-Base (donante), mistralai/Mistral-7B-v0.1 (receptor) |
| Alcance de la edicion | 42 hechos multi-palabra, bundle de 13 capas |
| Descargas / likes | 0 / 0 |

## Arquitectura y entrenamiento

El repositorio no contiene un modelo entrenado, sino un conjunto de deltas de pesos calculados analiticamente. El procedimiento emplea factorizacion QR, un «subject-guard nullspace» y una construccion denominada KDBR (blind erasure), según los comandos de autoverificacion incluidos en el `cookbook.py`. No hay pasos de gradiente, ni LoRA, ni ajuste fino: las ediciones se instalan sobre Mistral 7B v0.1 mediante un loader (`platos_imprint_v5_mt_load.apply_imprint_deltas`) y se aplican a 13 capas.

El diseño ataca la deriva multi-token escribiendo la secuencia completa de la respuesta en lugar de un unico token. El autor advierte que el proceso copia lo que Qwen responde sin contrastarlo con la verdad, de modo que los errores del modelo donante se transfieren tambien. La evaluacion se realizo sobre MQuAKE-Remastered CF9k (68 reformulaciones no vistas, respuestas de tres o más tokens) con el donante descargado, y el panel se reutilizo durante 7 rondas de desarrollo. El borrado completo de las 42 ediciones es limpio; el borrado parcial es menos fiable (al borrar 10 de 42, el 70,0 % de esas respuestas desaparecio).

## Capacidades

- Transferencia de hechos multi-palabra (respuestas de tres o más tokens) entre modelos de distinta familia.
- Instalacion de ediciones sin entrenamiento ni LoRA, aplicables sobre Mistral 7B v0.1.
- Reversion completa («blind erasure») de las 42 ediciones sin copia de seguridad de los pesos originales.
- Reversion parcial de subconjuntos de ediciones (funciona, pero con menor limpieza: 70,0 % de eliminacion al borrar 10 de 42).
- Autoverificacion en CPU (factorizacion QR, nullspace y matematica KDBR) en menos de un segundo.
- Ejemplo ejecutable completo en `COOKBOOK.md`, `cookbook.py` y `cookbook.ipynb`, con un hecho multi-token plantado deliberadamente incorrecto para demostrar la transferencia y el borrado.
- No incluye: generacion conversacional, codigo, razonamiento abierto, tool calling, agentes, vision ni audio (el autor indica explicitamente que chat, codigo y razonamiento abierto no se han evaluado).

## Casos de uso

- Investigacion en interpretabilidad mecanistica: instalar los 42 hechos y medir como se distribuyen las representaciones en las 13 capas editadas de Mistral 7B, con la opcion de retirar las ediciones para comparar el estado base frente al editado.
- Estudio de transferencia entre modelos: analizar por que una edicion calculada a partir de Qwen3 8B Base funciona en Mistral 7B v0.1, que tiene otra tokenizacion y otro espacio de activaciones, usando el ejemplo de «Rio de Janeiro» sobre «The Prado Museum is located in the city of» como caso controlado.
- Validacion de tecnicas de edicion de conocimiento: usar el par de cifras 35,3 % → 97,1 % en 68 reformulaciones no vistas como referencia reproducible para comparar metodos de edicion multi-token.
- Auditoria de borrado de ediciones: probar protocolos de desinstalacion de ediciones en pesos (completa frente a parcial, 10 de 42 con 70,0 % de exito) para diseñar procedimientos de rollback en modelos modificados.
- Docencia y divulgacion: el cookbook incluye un hecho incorrecto a proposito que demuestra que el cambio de respuesta proviene realmente de la edicion y no del conocimiento previo de Mistral, util para explicar edicion de pesos sin entrenamiento.
- Banco de pruebas de seguridad de ediciones: comprobar como se comporta Mistral 7B en preguntas colaterales sobre los sujetos editados, donde el autor reporta que conserva la respuesta antigua solo el 73,8 % de las veces.

## Benchmarks y rendimiento

| Metrica | Mistral 7B v0.1 sin editar | Con las ediciones | Conjunto |
|---|---|---|---|
| Precisión en respuestas completas de 3+ tokens (reformulaciones no vistas) | 35,3 % | 97,1 % | MQuAKE-Remastered CF9k, 68 reformulaciones, donante descargado |
| Conservacion de la respuesta antigua en preguntas colaterales sobre sujetos editados | no disponible | 73,8 % | Preguntas de distinto tipo sobre los sujetos editados |
| Exito de borrado al retirar 10 de 42 ediciones | no aplica | 70,0 % de esas respuestas eliminadas | Borrado parcial ciego |

El autor advierte que el 97,1 % es un resultado de desarrollo, no una prueba ciega, porque el panel se reutilizo durante 7 rondas. No hay datos de MMLU, HumanEval, GSM8K ni otros benchmarks estandar en la informacion disponible.

## Requisitos de hardware

- Inferencia: el autor indica que se necesita una GPU de 24 GB para cargar las ediciones sobre Mistral 7B v0.1 en PyTorch y Transformers.
- Qwen3 8B Base no es necesario para cargar las ediciones: solo se requiere Mistral 7B v0.1 desde su propia pagina.
- Dependencias: `torch`, `transformers`, `safetensors`, `huggingface_hub` y `numpy`.
- La autoverificacion (`python cookbook.py --self-test`) se ejecuta en CPU en menos de un segundo.
- Despliegue: no se documentan opciones de vLLM, llama.cpp, Ollama ni TGI; el flujo publicado es un loader de PyTorch/Transformers sobre Mistral 7B v0.1.
- Latencia y throughput: no disponibles.
- Tamaño del repositorio: 0,1 GB (solo ediciones, archivos de borrado, loader y ejemplo; no incluye los pesos de ninguno de los dos modelos).

## Comparativa con modelos similares

| Release | Modelo receptor | Hechos transferidos | Tipo de respuesta | Donante | Licencia |
|---|---|---|---|---|---|
| platos-imprint-multitoken-qwen3-mistral-v1 | Mistral 7B v0.1 | 42 | Multi-palabra (3+ tokens) | Qwen3 8B Base | apache-2.0 |
| platos-imprint-mistral-qwen7b-v1 | Modelo Qwen | no disponible | Un solo token | Mistral | no disponible |
| platos-imprint-mamba2-2.7b-qwen7b-multitoken-v1 | Mamba-2 2.7B (sin atencion) | no disponible | Multi-palabra | Qwen 7B | no disponible |

Los tres releases pertenecen al mismo autor y comparten metodologia (ediciones de pesos sin entrenamiento). No se dispone de comparacion con tecnicas externas de edicion de conocimiento (por ejemplo, ROME, MEMIT o LoRA) en la informacion proporcionada.

## Limitaciones y advertencias

- Es un lanzamiento de investigacion, no un modelo para conversar: el autor lo indica de forma explicita.
- El 97,1 % procede de un panel reutilizado durante 7 rondas de desarrollo sobre el mismo conjunto de prueba, por lo que no es una evaluacion ciega.
- La evaluacion cubre unicamente respuestas de entidades en ingles; no se han probado chat, codigo ni razonamiento abierto.
- Las ediciones copian lo que Qwen responde sin verificar la veracidad, por lo que los errores del modelo donante se transfieren igualmente.
- Coste colateral: en preguntas de distinto tipo sobre los sujetos editados, Mistral conserva su respuesta antigua solo el 73,8 % de las veces.
- El borrado completo de las 42 ediciones es limpio; el borrado parcial es menos fiable (70,0 % de eliminacion al retirar 10 de 42).
- No se ha evaluado el efecto de las ediciones sobre el resto del conocimiento de Mistral 7B v0.1 fuera de los sujetos editados.
- Licencia apache-2.0 para el repositorio de ediciones; el uso de Mistral 7B v0.1 y Qwen3 8B Base queda sujeto a las licencias de sus respectivos modelos base.
- El repositorio no contiene pesos completos: sin el modelo base no es ejecutable.

## Enlaces

- Hugging Face: https://huggingface.co/oneiron-dev/platos-imprint-multitoken-qwen3-mistral-v1
- Metadatos de release en JSON: https://huggingface.co/oneiron-dev/platos-imprint-multitoken-qwen3-mistral-v1/resolve/main/oneiron-release.json
- Release de un solo token: https://huggingface.co/oneiron-dev/platos-imprint-mistral-qwen7b-v1
- Release Mamba-2 multi-token: https://huggingface.co/oneiron-dev/platos-imprint-mamba2-2.7b-qwen7b-multitoken-v1
- Modelo donante: https://huggingface.co/Qwen/Qwen3-8B-Base
- Modelo receptor: https://huggingface.co/mistralai/Mistral-7B-v0.1
