# thepatch/drumform-v1-GGUF

## Resumen

Drumform v1 GGUF es la conversion a formato GGUF de Drumform v1, un sintetizador neuronal de bateria de codigo abierto desarrollado por Sebastien Larivee. El modelo recibe una descripcion textual de un golpe de percusion (bombo, caja, palmada, charles, platillo o percusion generica) y genera un WAV mono a 44,1 kHz. Esta publicacion, a cargo del usuario `thepatch`, no aporta pesos nuevos: empaqueta el modelo original en tres ficheros GGUF para su uso con drumform.cpp.

La relevancia practica de estos ficheros es de despliegue: permiten ejecutar el sintetizador sin Python, con un binario de linea de comandos o un instrumento VST3 sobre ggml. Cada GGUF contiene el encoder de texto y las redes auxiliares completas, de modo que basta un unico fichero. El modelo base tiene 133.508.444 parametros y el repositorio ocupa 1,1 GB.

La arquitectura declarada en las etiquetas del Hub es de flow matching aplicado a sintesis de audio, con un encoder de texto Potion Base 8M de MinishLab integrado en el grafo. La licencia es MIT tanto para los pesos originales como para estos ficheros.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Flow matching para sintesis de audio (etiqueta `flow-matching`); detalles internos no disponibles en la informacion proporcionada |
| Parametros totales | 133.508.444 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | f32, f16, q8_0 (solo se cuantizan las matrices grandes del generador; el resto permanece en precision completa) |
| Idiomas soportados | No disponible (las entradas son descripciones en texto; la model card no declara idiomas) |
| Licencia | MIT |
| Formato de pesos | GGUF (generado con `tools/convert_to_gguf.py` de drumform.cpp) |

Ficheros incluidos:

| Fichero | Tamano | Nota del autor |
|---|---:|---|
| `drumform-v1-f32.gguf` | 510 MiB | Referencia |
| `drumform-v1-f16.gguf` | 304 MiB | Muy cercano al original; recomendado para empezar |
| `drumform-v1-q8_0.gguf` | 207 MiB | Mismo tipo de golpe con pequenas diferencias |

## Arquitectura y entrenamiento

El modelo se describe como un sintetizador neuronal de bateria basado en flow matching: a partir de una condicion textual se genera una forma de onda a 44,1 kHz. El grafo completo incluye un encoder de texto Potion Base 8M (MinishLab, MIT) y varias redes auxiliares de menor tamano, que se mantienen en precision completa en las tres conversiones. Solo las matrices grandes del generador cambian de tipo en q8_0 y f16.

La informacion disponible no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de ajuste como RLHF o DPO; la model card original de `sebastienlarivee/drumform-v1` es la referencia indicada por el autor para esos datos y para las limitaciones del modelo. La conversion se realizo desde la revision `82954d8879a22158f3d300ffc2cbf0b4523b1cc8` verificando cada fichero origen contra el manifiesto de la release, y los hashes reproducibles estan en `SHA256SUMS`.

## Capacidades

- Sintesis de audio a partir de texto: genera golpes individuales de bombo, caja, palmada, charles, platillo y percusion.
- Salida en WAV a 44,1 kHz.
- Control por prompt descriptivo, por ejemplo "short papery snare in a small room".
- Control de semilla (`--seed`) para reproducibilidad en la CLI.
- Modo de detalle y control de cola (tail) de la senal, segun la comparacion de 19 peticiones que cubren cada instrumento.
- Ejecucion sin Python mediante drumform.cpp (CLI y VST3), sobre ggml.
- No soporta tool calling, agentes, vision ni razonamiento multi-paso: es un modelo de sintesis de audio, no un modelo de lenguaje conversacional.
- Multilingue: no disponible.

## Casos de uso

- Produccion musical en DAW: cargar el VST3 de drumform.cpp con `drumform-v1-f16.gguf` y generar variaciones de caja o bombo por prompt dentro de la sesion, sin salir del entorno de audio.
- Diseno de kits personalizados: generar decenas de golpes con semillas distintas y curar una libreria de samples propia a partir de descripciones ("tight closed hat", "deep 808 kick").
- Prototipado rapido en linea de comandos: usar `drumform-cli` para producir WAVs de forma automatizada en scripts de build o pipelines de assets, con una sola dependencia binaria.
- Integracion en herramientas C++ o de audio nativo: enlazar la libreria de drumform.cpp en un motor de juego o sampler para sintetizar percusion en tiempo de ejecucion sin runtime de Python.
- Educacion y demostracion de flow matching: al ser un modelo pequeno (133,5 M de parametros) con pesos abiertos y conversion reproducible, sirve para estudiar sintesis generativa de audio en un portatil.
- Experimentacion con cuantizacion en audio: comparar f32, f16 y q8_0 (510, 304 y 207 MiB) en calidad percibida y consumo, con una referencia de error documentada de -82 dB en CPU con f32.
- Generacion de variaciones con control de coste: usar q8_0 en entornos con poco almacenamiento o en dispositivos embebidos, aceptando pequenas diferencias respecto al original.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El unico dato cuantitativo de fidelidad es la comparacion con el motor Python sobre 19 peticiones que cubren cada instrumento, modo de detalle y cola:

| Conversion y dispositivo | Diferencia frente al motor Python |
|---|---|
| f32 en CPU | -82 dB o menos |
| GPU (precision reducida) | Aproximadamente -50 dB |

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; por tamano de fichero, entre 207 MiB (q8_0) y 510 MiB (f32) de pesos, mas el consumo del runtime ggml.
- Cabe en cualquier GPU de consumo actual y en CPU: el autor reporta ejecucion en CPU con f32 y en GPU con precision reducida.
- GPU recomendadas: no disponibles; el modelo es lo bastante pequeno para no requerir A100, H100 ni RTX 4090.
- Opciones de despliegue: exclusivamente drumform.cpp (aplicacion independiente, VST3 y `drumform-cli`). No funciona con la version Python, que descarga los pesos oficiales por su cuenta, ni carga en llama.cpp.
- Latencia y throughput: no disponibles. Solo se indica que la GPU calcula en menor precision y que el resultado difiere unos -50 dB.
- Instalacion de ficheros: en Windows `%LOCALAPPDATA%\Drumform\models`; en macOS `~/Library/Application Support/Drumform/models`, o seleccion manual desde la ventana del programa.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye otros sintetizadores de bateria neuronales ni datos comparativos con alternativas de la misma categoria.

## Limitaciones y advertencias

- Los GGUF solo son compatibles con drumform.cpp; no cargan en llama.cpp ni en la implementacion Python oficial.
- Solo se cuantizan las matrices grandes del generador; el resto de redes permanece en precision completa, por lo que el ahorro de tamano es menor de lo habitual en cuantizaciones GGUF.
- La rama q8_0 no es identica al original: el propio autor la describe como "el mismo tipo de golpe, con pequenas diferencias".
- En GPU la fidelidad baja a unos -50 dB frente al motor Python, debido a la menor precision de calculo.
- Las etiquetas del Hub no declaran idiomas soportados; el comportamiento multilingue de los prompts no esta documentado.
- No hay datos publicados de sesgos, riesgo de alucinacion ni evaluaciones subjetivas de calidad en la informacion disponible; se remite a la model card del modelo base.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta: es una publicacion reciente y sin validacion de la comunidad.
- Licencia MIT en pesos y en el encoder Potion Base 8M (tambien MIT), sin restricciones declaradas para uso comercial; los detalles de terceros estan en `THIRD_PARTY.md`.

## Enlaces

- Repositorio GGUF: https://huggingface.co/thepatch/drumform-v1-GGUF
- Pesos oficiales (modelo base): https://huggingface.co/sebastienlarivee/drumform-v1
- Codigo, entrenamiento y arquitectura: https://github.com/sebastienlarivee/drumform
- Demo en navegador (Drumform Studio): https://huggingface.co/spaces/sebastienlarivee/drumform
- Runtime de inferencia (drumform.cpp): https://github.com/betweentwomidnights/drumform.cpp
- Script de conversion: https://github.com/betweentwomidnights/drumform.cpp/blob/main/tools/convert_to_gguf.py
- Encoder de texto (Potion Base 8M): https://huggingface.co/minishlab/potion-base-8M
