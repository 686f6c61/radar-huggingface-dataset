# ThinkOff/MiniCPM5-15B-A2.5B-NVFP4-experts

## Resumen

MiniCPM5-15B-A2.5B-NVFP4-experts es una cuantizacion del modelo open source MiniCPM5-15B-A2.5B de OpenBMB, realizada por ThinkOff. Se trata de un transformer de arquitectura mixture-of-experts (MoE) con 15.000 millones de parametros totales y 2.500 millones activos por token, cuyos pesos de expertos han sido convertidos a NVFP4 (coma flotante de 4 bits en grupos de 16) para reducir el espacio en disco y permitir la ejecucion en dispositivos moviles.

La relevancia de esta variante radica en el motor TensorFold de LocalFrontier, que mantiene los pesos densos en memoria y lee solo los expertos necesarios para cada token desde almacenamiento. El autor reporta velocidades de 10-12 tokens por segundo en un Galaxy S26 Ultra y 7-8 tokens por segundo en un iPhone Duo, lo que situa al modelo en el nicho de inferencia local en movil con un MoE de gran tamano.

La ficha se centra en esta cuantizacion concreta; los detalles de arquitectura, entrenamiento y capacidades del modelo base no estan incluidos en la informacion disponible y se indican como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-experts (MoE), transformer; capas 1-27 con expertos en NVFP4, resto en BF16 |
| Parametros totales | 15B (segun nombre del modelo; recuento no verificado) |
| Parametros activos | 2.5B (segun nombre del modelo; recuento no verificado) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NVFP4 (4-bit float, grupos de 16) en expertos de capas 1-27; BF16 en el resto de pesos |
| Idiomas soportados | en, zh |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (tamano del repo: 10.5 GB) |

## Arquitectura y entrenamiento

El modelo base es un transformer con arquitectura mixture-of-experts de 15B parametros totales y 2.5B activos. En esta variante de ThinkOff, los pesos de los expertos de las capas 1 a 27 se convierten a NVFP4 (formato de coma flotante de 4 bits con cuantizacion en grupos de 16), mientras que el resto de pesos permanece en BF16. El tokenizador y la plantilla de chat son los originales del modelo base.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, el uso de RLHF o DPO, ni innovaciones tecnicas del modelo base. Tampoco se han publicado resultados de evaluacion de la perdida de calidad derivada de la cuantizacion. La unica validacion reportada es de fidelidad numerica: con el motor TensorFold en un Mac, la decodificacion greedy produjo los mismos tokens que la implementacion de referencia con los mismos pesos NVFP4 (32 de 32 en tres prompts cortos y 128 de 128 en un prompt de 263 tokens).

## Capacidades

- Generacion de texto y conversacion en ingles y chino.
- Inferencia en dispositivo (on-device) mediante el motor TensorFold de LocalFrontier, disenado para leer expertos bajo demanda desde almacenamiento.
- Decodificacion greedy reproducible frente a la implementacion de referencia con los mismos pesos cuantizados.
- Soporte de tool calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades de vision, audio o modo de razonamiento extendido: no disponible.

## Casos de uso

- Asistente conversacional en movil sin conexion: el modelo puede ejecutarse en un Galaxy S26 Ultra o un iPhone Duo con 7-12 tokens por segundo, lo que permite conversaciones interactivas en ingles y chino sin enviar datos a la nube.
- Prototipado de aplicaciones on-device con LocalFrontier: al integrarse en el motor TensorFold (soporte a partir de LocalFrontier 0.6), sirve para construir asistentes locales que aprovechan un MoE de 15B con solo 2.5B activos.
- Evaluacion de cuantizacion NVFP4 en MoE: util como referencia practica para comparar fidelidad numerica y velocidad frente al modelo base en BF16.
- Despliegue en entornos con almacenamiento limitado: el repo de 10.5 GB permite cargar el modelo en dispositivos con menos de 16 GB de almacenamiento disponible, gracias a que solo los expertos de capas 1-27 estan cuantizados y el resto se mantiene en BF16.
- Investigacion sobre lectura de expertos bajo demanda: permite medir el impacto del acceso a expertos desde almacenamiento en latencia y throughput en hardware movil.
- Aplicaciones bilingues en ingles y chino para mercados con restricciones de privacidad, donde el procesamiento local es un requisito.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor indica explicitamente que no ha ejecutado benchmarks y que desconoce el coste de calidad de la conversion frente al modelo original.

La unica medicion de rendimiento reportada es de velocidad en dispositivos moviles: aproximadamente 10-12 tokens por segundo en un Galaxy S26 Ultra y 7-8 tokens por segundo en un iPhone Duo, en builds de prueba del motor TensorFold.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El autor no publica cifras de memoria; el repo ocupa 10.5 GB en disco.
- GPU recomendadas: no disponible.
- Cabe en GPU de consumo: no disponible; el diseno apunta a ejecucion en moviles (Galaxy S26 Ultra, iPhone Duo) con el motor TensorFold, no a GPUs de escritorio.
- Opciones de despliegue: TensorFold (LocalFrontier 0.6 o posterior). El autor indica que no ha probado estos archivos en Transformers, vLLM, SGLang ni otros motores.
- Latencia y throughput estimados: 10-12 tokens por segundo en Galaxy S26 Ultra y 7-8 tokens por segundo en iPhone Duo, segun builds de prueba del autor.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ThinkOff/MiniCPM5-15B-A2.5B-NVFP4-experts | 15B totales / 2.5B activos (no verificado) | no disponible | Sin benchmarks; 7-12 tok/s en movil | Apache 2.0 | Hugging Face |
| openbmb/MiniCPM5-15B-A2.5B (base) | 15B totales / 2.5B activos (no verificado) | no disponible | no disponible | Apache 2.0 | Hugging Face |
| Otras cuantizaciones de MiniCPM5-15B-A2.5B | no disponible | no disponible | no disponible | Apache 2.0 | no disponible |

La comparativa se limita al modelo base y a esta variante cuantizada; no se dispone de datos de rendimiento ni de otras alternativas comparables en la informacion proporcionada.

## Limitaciones y advertencias

- No se han ejecutado benchmarks: se desconoce la perdida de calidad introducida por la cuantizacion NVFP4 frente al modelo base en BF16.
- Los archivos no se han probado en Transformers, vLLM, SGLang ni otros motores; solo se validaron con el motor TensorFold y la implementacion de referencia del autor.
- El soporte en LocalFrontier llega a partir de la version 0.6; versiones anteriores no cargaran el modelo.
- El recuento de parametros (15B totales, 2.5B activos) no esta verificado y procede del nombre del modelo.
- Idiomas limitados a ingles y chino; no se documenta soporte para castellano.
- Riesgo de alucinacion y sesgos: no disponible, al no haber evaluaciones publicadas.
- La licencia Apache 2.0 permite uso comercial, pero se recomienda validar la calidad tras la cuantizacion antes de desplegar en produccion.
- El modelo esta orientado a inferencia en movil con TensorFold; no hay garantia de funcionamiento en pipelines de servidor convencionales.

## Enlaces

- Hugging Face: https://huggingface.co/ThinkOff/MiniCPM5-15B-A2.5B-NVFP4-experts
- Modelo base: https://huggingface.co/openbmb/MiniCPM5-15B-A2.5B
- Repositorio OpenBMB MiniCPM: https://github.com/OpenBMB/MiniCPM
- LocalFrontier: https://localfrontier.app
- Perfil del autor: https://huggingface.co/ThinkOff
