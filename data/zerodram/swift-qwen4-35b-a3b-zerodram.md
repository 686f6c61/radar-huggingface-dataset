# zerodram/Swift-Qwen4-35B-A3B-ZeroDRAM

## Resumen

Swift-Qwen4-35B-A3B-ZeroDRAM es un complemento de bajo rango (unos 51 MB) que aproxima la diferencia entre el modelo base Qwen4-35B-A3B y su version ajustada Swift-Qwen4-35B-A3B, ambos de arquitectura MoE con 35.000 millones de parametros totales y 3.000 millones activos. Lo publica el usuario zerodram (vinculado al proyecto ZeroDRAM) y esta pensado para aplicarse sobre el fichero `qwen4-35b.zdram` de ZeroDRAM, una runtime orientada a ejecutar modelos grandes con poca memoria mediante descarga de pesos desde SSD.

El modelo no contiene los pesos originales: almacena unicamente la diferencia entre ambos modelos, reducida a 32 direcciones por matriz y redondeada a 16 bits. Es relevante porque permite obtener un comportamiento cercano al del ajuste de UkisAI con un incremento de disco de unos 51 MB, sin duplicar un repositorio de 17,8 GB. El formato resultante solo funciona con ZeroDRAM 3.8.1 o superior.

La licencia es Apache-2.0, heredada de los modelos originales, y los idiomas declarados son ingles, chino, italiano, frances, aleman y espanol.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (heredada de Qwen4-35B-A3B); el complemento solo modifica matrices de atencion |
| Parametros totales | 35.000 millones (modelo base); complemento de ~51 MB en baja precision |
| Parametros activos | 3.000 millones (MoE, segun el nombre del modelo base) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el complemento se almacena en 16 bits; el fichero base usa el formato propietario `.zdram`) |
| Idiomas soportados | en, zh, it, fr, de, es |
| Licencia | Apache-2.0 |
| Formato de pesos | `.zdram` (formato propietario de ZeroDRAM); no es safetensors ni GGUF |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de mezcla de expertos con 35.000 millones de parametros totales y 3.000 millones activos. La variante Swift-Qwen4-35B-A3B de UkisAI se obtuvo mediante ajuste fino orientado a reducir la longitud de las cadenas de razonamiento ("pensar con menos palabras"), y segun la model card difiere del original solo en las matrices de atencion.

El fichero de zerodram no es un entrenamiento nuevo: es una descomposicion de bajo rango de la diferencia entre Swift-Qwen4-35B-A3B y Qwen4-35B-A3B, calculada con las herramientas del repositorio ZeroDRAM. Se conservan las 32 direcciones principales de cada matriz (existe tambien una variante `rank-64` de 102 MB) y se redondea a 16 bits. No se documenta numero de tokens de entrenamiento, composicion del dataset, ni si hubo RLHF o DPO en el modelo base o en el ajuste.

## Capacidades

- Generacion de texto y conversacion multi-turno en seis idiomas (en, zh, it, fr, de, es).
- Razonamiento con modo de pensamiento explicito, activable con el flag `--think` en ZeroDRAM (etiquetas think).
- El ajuste Swift reduce la verbosidad de las cadenas de razonamiento respecto al Qwen4 original.
- Descarga de pesos desde SSD para reducir el uso de RAM, con un parametro `--memory` configurable (ejemplo de la documentacion: 8000).
- Soporte de tool calling, function calling y agentes: no disponible en la informacion proporcionada (depende del modelo base, no documentado en esta ficha).
- Vision, audio: no disponible.

## Casos de uso

- Inferencia local en equipos con poca RAM: el modelo se ejecuta con ZeroDRAM descargando pesos desde SSD, adecuado para portatiles o estaciones con 8-16 GB de RAM donde un MoE de 35B no cabria en memoria.
- Razonamiento conciso en produccion: al reducir la longitud de las cadenas de pensamiento, el ajuste Swift disminuye el numero de tokens generados por respuesta, lo que abarata el coste por consulta frente al Qwen4 original.
- Experimentacion academica con tecnicas de compresion: el complemento de bajo rango permite reproducir estudios sobre delta-compression de modelos, ya que se publican las metricas de divergencia y el codigo de generacion.
- Despliegue en entornos con almacenamiento rapido NVMe: la arquitectura de SSD-offload de ZeroDRAM aprovecha discos NVMe para servir el modelo con latencia aceptable en escenarios de un solo usuario.
- Evaluacion comparativa de fine-tunes: permite alternar entre el comportamiento Qwen4 y el Swift cambiando un fichero de 51 MB, sin volver a descargar el modelo completo.
- Chat multilingue ligero: cubre conversacion en ingles, chino, italiano, frances, aleman y espanol con un unico modelo y sin duplicar pesos por idioma.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo aporta una medida de divergencia frente a Swift-Qwen4-35B-A3B en una prueba pequena (dos respuestas, 376 tokens):

| Configuracion | Divergencia | Mismo token mas probable |
|---|---|---|
| Qwen4 sin complemento | 0,0247 | 96,3 % |
| Este complemento (51 MB, rango 32) | 0,0132 | 97,1 % |
| Variante `rank-64` (102 MB) | 0,0120 | 97,6 % |

El autor advierte explicitamente de que no ha repetido los benchmarks publicados por UkisAI y que el redondeo del fichero base `.zdram` introduce un error mayor que la propia diferencia recuperada.

## Requisitos de hardware

- El modelo no se carga integro en RAM: ZeroDRAM descarga pesos desde SSD, por lo que el requisito principal es almacenamiento (NVMe recomendado) y el parametro `--memory` (ejemplo de la documentacion: 8000, en MB).
- VRAM estimada: no disponible; la runtime esta orientada a memoria del sistema y disco, no a GPU.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible (no se documenta soporte CUDA).
- Opciones de despliegue: exclusivamente ZeroDRAM 3.8.1 o superior, con el fichero `qwen4-35b.zdram` en la misma carpeta; no hay soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Swift-Qwen4-35B-A3B-ZeroDRAM (este) | 35B totales / 3B activos (base) + complemento de 51 MB | no disponible | divergencia 0,0132 frente al fine-tune | Apache-2.0 | solo ZeroDRAM |
| ukisai/Swift-Qwen4-35B-A3B | 35B totales / 3B activos | no disponible | referencia (benchmarks del autor, no replicados aqui) | Apache-2.0 | pesos completos en Hugging Face |
| Qwen/Qwen4-35B-A3B | 35B totales / 3B activos | no disponible | referencia del modelo original | Apache-2.0 | pesos completos en Hugging Face |
| dgjy/Qwen4-35B-A3B-ZeroDRAM | 35B totales / 3B activos | no disponible | fichero `.zdram` base sobre el que se aplica este complemento | Apache-2.0 | ZeroDRAM |

## Limitaciones y advertencias

- Los pesos no son originales: se calculan con las herramientas de ZeroDRAM a partir de los modelos publicados y solo funcionan con esa runtime.
- El modelo no esta creado ni verificado por UkisAI, Alibaba ni el equipo de Qwen.
- La fidelidad al ajuste Swift es parcial: con rango 32 se recupera aproximadamente la mitad de la diferencia; con `rank-64` algo mas, pero nunca exacta.
- El redondeo a 16 bits del fichero base introduce un error mayor que la diferencia que recupera el complemento.
- Las metricas de divergencia se basan en una prueba muy pequena (dos respuestas, 376 tokens); el autor indica que hay una evaluacion mayor en curso.
- Los benchmarks reportados por UkisAI no se han replicado sobre esta variante.
- Formato propietario `.zdram`: no es convertible a safetensors ni GGUF con la informacion disponible.
- Riesgo de alucinacion, sesgos y limitaciones de contexto propias del modelo base: no documentados en esta ficha.
- Licencia Apache-2.0: permite uso comercial, pero conviene verificar las condiciones de los modelos base originales.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/zerodram/Swift-Qwen4-35B-A3B-ZeroDRAM
- Modelo base: https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B
- Modelo Qwen4 original: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Fichero ZeroDRAM base: https://huggingface.co/dgjy/Qwen4-35B-A3B-ZeroDRAM
- Repositorio ZeroDRAM: https://github.com/andreaaaaaaaaa11111/ZeroDRAM
- Herramientas de compresion de ZeroDRAM: https://github.com/andreaaaaaaaaa11111/ZeroDRAM/tree/main/large
