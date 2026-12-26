# Tyare/akehook-gemma-4-e2b

## Resumen

AkeHook Gemma 4 E2B es una variante recortada de Gemma 4 E2B de Google DeepMind, adaptada por el desarrollador Tyare para la aplicacion Android de codigo abierto AkeHook. El modelo original es un modelo multimodal pequeno orientado a inferencia en dispositivo mediante la libreria LiteRT-LM; esta version elimina las capacidades de vision y audio y reduce el vocabulario de 262.144 a 49.280 tokens, conservando unicamente el subconjunto necesario para ruso, ingles, ucraniano, kazajo, aleman y polaco.

El resultado es un unico archivo `.litertlm` de 993.853.440 bytes (aproximadamente 994 MB frente a los 2.482 MB originales), con los pesos supervivientes sin modificar. La licencia Apache 2.0 se mantiene, aunque el propio autor aclara que no se trata de un lanzamiento oficial de Google.

Su relevancia practica es acotada: es un ejemplo de poda de vocabulario y modalidades para reducir el peso de un modelo de vision-lenguaje de extremo a extremo hasta que resulte viable en un telefono, a costa de perder multimodalidad y la mayor parte de la cobertura idiomatica. No incluye evaluacion con benchmarks.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base Gemma 4 E2B; transformer con embeddings de texto reducidos) |
| Parametros totales | no disponible (el nombre del modelo base indica 2B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (formato LiteRT-LM precompilado; el autor no detalla esquema de cuantizacion) |
| Idiomas soportados | ruso, ingles, ucraniano, kazajo, aleman y polaco |
| Licencia | Apache 2.0 |
| Formato de pesos | `.litertlm` (`gemma-4-E2B-akehook.litertlm`, 993.853.440 bytes, SHA-256 `8bb873850c5e753c278719412e9b3e3ea4a9e873056a48937cb27ad8d865dd14`) |
| Tamano del repositorio | 1,0 GB |
| Libreria | litert-lm |
| Modelo base | litert-community/gemma-4-E2B-it-litert-lm |
| Descargas / likes | 0 / 0 |

## Arquitectura y entrenamiento

No hay informacion sobre la arquitectura interna ni sobre el entrenamiento original del modelo base Gemma 4 E2B en la informacion proporcionada. El autor explica que el modelo derivado se ha obtenido podando el modelo base: se retiran las modalidades de vision y audio y se recorta el vocabulario de 262.144 a 49.280 entradas, manteniendo los tokens necesarios para ruso, ingles, ucraniano, kazajo, aleman y polaco. Los pesos que permanecen no han sido modificados, por lo que no hay un reentrenamiento ni un finetune adicional declarado.

El procedimiento de poda esta documentado en `tools/gemma` del repositorio `AkezhanWithMotorola/Akezhan-iOS`. El autor indica que el modelo se ha probado con LiteRT-LM 0.21.0 sobre la CPU de un ordenador, sin mediciones ni evaluacion con benchmarks.

## Capacidades

- Generacion de texto en ruso, ingles, ucraniano, kazajo, aleman y polaco.
- Capacidades de instrucciones conversacionales heredadas del modelo base `-it` (el efecto concreto tras el recorte de vocabulario no esta documentado).
- Inferencia en dispositivo en Android mediante LiteRT-LM.
- Soporte de vision: no disponible; el autor declara que se ha eliminado.
- Soporte de audio: no disponible; el autor declara que se ha eliminado.
- Tool calling / function calling: no disponible (no documentado).
- Uso como agente o razonamiento multi-paso: no disponible (no documentado).
- Capacidades multilingues fuera de los seis idiomas conservados: el autor indica que otros idiomas salen mal o no salen.

## Casos de uso

- Asistente de chat local en la app AkeHook: el modelo se integra como motor de texto en un telefono Android con LiteRT-LM, aprovechando que el archivo pesa menos de 1 GB y no requiere conectividad ni servidores externos.
- Clasificacion y resumen de textos en ruso, ucraniano, kazajo o polaco dentro de una aplicacion movil: el vocabulario conservado cubre estas lenguas y evita depender de APIs en la nube.
- Generacion de respuestas en ingles para interfaces de usuario en dispositivo: el ingles figura entre los seis idiomas soportados y el modelo es la version `-it` del base.
- Prototipado de aplicaciones offline con presupuesto de almacenamiento reducido: el recorte de 2.482 MB a 994 MB facilita empaquetar el modelo en apps o distribuciones con limites de tamano.
- Traduccion y reescritura de textos entre pares como ruso-ucraniano o aleman-polaco: los seis idiomas conservados son los necesarios para estos pares, aunque el autor no documenta calidad de traduccion.
- Procesamiento local de notas y mensajes de usuario en entornos sin red (por ejemplo, aplicaciones de comunicacion con privilegios restringidos): el formato LiteRT-LM evita la carga de un runtime pesado en Android.
- Banco de trabajo para experimentos de poda de vocabulario: el script publicado en `tools/gemma` permite reproducir el procedimiento sobre otros modelos LiteRT-LM.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor indica explicitamente que el modelo no se ha medido con ningun benchmark y que solo se ha probado con LiteRT-LM 0.21.0 sobre CPU.

## Requisitos de hardware

- Tamano en disco del archivo `.litertlm`: 993.853.440 bytes, aproximadamente 994 MB; es el requisito minimo de almacenamiento para desplegarlo.
- VRAM/RAM estimada para inferencia: no disponible en la informacion proporcionada. El autor solo documenta una prueba sobre CPU de un ordenador con LiteRT-LM 0.21.0.
- GPU recomendadas: no disponibles; el runtime LiteRT-LM esta orientado a ejecucion en dispositivo (Android), con soporte de CPU y aceleradores moviles.
- Encaje en GPU de consumo: no disponible. El tamano del archivo sugiere que la carga en memoria de un telefono moderno es posible, pero no hay mediciones publicadas.
- Opciones de despliegue: LiteRT-LM 0.21.0 es la unica ruta documentada. vLLM, llama.cpp, Ollama o TGI no son compatibles con el formato `.litertlm` segun la informacion disponible.
- Latencia y throughput: no disponibles; no hay datos publicados.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Multimodalidad | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|---|
| AkeHook Gemma 4 E2B (este modelo) | no disponible (base E2B, ~2B) | no disponible | solo texto | ru, en, uk, kk, de, pl | Apache 2.0 | `.litertlm` |
| litert-community/gemma-4-E2B-it-litert-lm (modelo base) | no disponible (E2B) | no disponible | vision y audio segun el autor | no disponible (vocabulario completo de 262.144 tokens) | Apache 2.0 | `.litertlm` |

No se dispone de datos de otros modelos comparables en la informacion proporcionada. La comparacion principal es contra el modelo base, del que esta variante se distancia por: texto unicamente, 6 idiomas frente al vocabulario completo, 994 MB frente a 2.482 MB y pesos sin cambios.

## Limitaciones y advertencias

- Solo texto: las capacidades de vision y audio del modelo base han sido eliminadas.
- Cobertura idiomatica limitada: cualquier idioma fuera de ruso, ingles, ucraniano, kazajo, aleman y polaco produce salidas deficientes o nulas segun el autor.
- No es un lanzamiento de Google: el autor lo declara explicitamente; el mantenimiento y la calidad dependen del repositorio AkeHook.
- Sin evaluacion: no existen benchmarks ni mediciones de latencia, por lo que no hay garantia cuantificada de rendimiento.
- Riesgo de alucinacion: no documentado para este modelo, pero inherente a un modelo de lenguaje pequeno; no se ha realizado ninguna evaluacion de fidelidad.
- Sesgos: no disponibles; no se ha publicado ningun analisis.
- Compatibilidad de runtime: el archivo depende de LiteRT-LM 0.21.0; las versiones de la libreria pueden no ser intercambiables.
- Licencia: Apache 2.0 permite uso comercial, siempre que se cumpla con los terminos de la licencia del modelo base de Google DeepMind.
- Repositorio sin uso registrado: 0 descargas y 0 likes en el momento de la consulta.
- Atomizacion del vocabulario: al recortar de 262.144 a 49.280 tokens, la tokenizacion de los idiomas conservados puede fragmentar mas los textos, lo que afecta al coste de contexto y a la calidad; no hay mediciones publicadas.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Tyare/akehook-gemma-4-e2b
- Modelo base: https://huggingface.co/litert-community/gemma-4-E2B-it-litert-lm
- Aplicacion AkeHook: https://github.com/AkezhanWithMotorola/Akezhan-iOS
- Herramientas de poda: https://github.com/AkezhanWithMotorola/Akezhan-iOS/tree/main/tools/gemma
