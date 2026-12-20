# nongaussian/num2kor-gru-seq2seq

## Resumen

`nongaussian/num2kor-gru-seq2seq` es un modelo seq2seq encoder-decoder basado en GRU desarrollado por el usuario nongaussian, disenado para convertir numeros arabigos en numerales coreanos (수사). Se trata de un modelo de caracter educativo, pensado para practicar la arquitectura clasica de seq2seq anterior a los Transformers, con un vocabulario muy reducido y un tamano de parametros minimo.

El problema que resuelve es acotado: la conversion de cadenas de digitos (hasta 10 digitos, rango 0 a aproximadamente 10.000 millones) a su representacion textual en coreano, por ejemplo "22878" a "이만 이천팔백칠십팔". No es un modelo de lenguaje general: no genera texto libre, no razona y no soporta conversacion.

Su relevancia es exclusivamente pedagogica. Al tener una arquitectura transparente (GRU de 3 capas, dimension oculta 256, sin atencion), permite inspeccionar el flujo de estados ocultos entre encoder y decoder y entender los fundamentos de la traduccion secuencia a secuencia antes de abordar modelos basados en atencion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Seq2seq encoder-decoder con GRU (sin atencion) |
| Parametros totales | No disponible (no se indica el recuento; con embedding 32, 3 capas GRU de 256 y salida 256x19 el orden de magnitud es de cientos de miles) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (entrada de hasta 10 digitos; sin ventana definida) |
| Tipos de cuantizacion | No disponible (pesos PyTorch en punto flotante, sin versiones cuantizadas publicadas) |
| Idiomas soportados | Coreano (ko) |
| Licencia | MIT |
| Formato de pesos | PyTorch `state_dict` (`num2kor.encoder.pt`, `num2kor.decoder.pt`) |

## Arquitectura y entrenamiento

El modelo sigue el esquema clasico de Sutskever et al. (2014): un encoder GRU de 3 capas y dimension oculta 256 procesa la secuencia de digitos y su ultimo estado oculto se usa como estado inicial del decoder, tambien GRU de 3 capas y 256 unidades. La salida pasa por una capa `Linear(256, 19)` que proyecta al vocabulario de destino. La decodificacion es greedy, sin beam search ni atencion.

La tokenizacion es a nivel de caracter: el vocabulario de entrada tiene 13 simbolos (`<pad>`, `<bos>`, `<eos>` y los digitos 0-9) y el de salida 19 (los tres especiales mas 16 caracteres coreanos: 영, 일, 이, 삼, 사, 오, 육, 칠, 팔, 구, 십, 백, 천, 만, 억 y espacio). La dimension de embedding es 32.

El entrenamiento usa 100.000 pares numero-numeral coreano del repositorio `class-2026-nlp`, con valores entre 0 y aproximadamente 10.000 millones y una distribucion sesgada hacia numeros de 5 a 10 digitos (15.000 ejemplos por longitud). Se hizo un split aleatorio con semilla 42: solo 8.000 pares para entrenamiento y 92.000 para validacion. La perdida es cross-entropy por token excluyendo `<pad>`, con teacher forcing, optimizador Adam, learning rate 1e-4, batch size 16 y 100 epocas.

## Capacidades

- Conversion de numeros arabigos a numerales coreanos (수사) en el rango 0 a aproximadamente 10.000 millones.
- Generacion secuencia a secuencia a nivel de caracter con decodificacion greedy.
- Inspeccion directa de las clases `Encoder` y `Decoder` por separado, util para analisis didactico de estados ocultos.
- Carga mediante `Num2Kor.from_pretrained()` desde ruta local o repo id de Hugging Face.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No tiene capacidades multilingues: solo coreano.
- No dispone de modo thinking, vision ni audio.

## Casos de uso

- Docencia de arquitecturas seq2seq: el modelo permite mostrar en clase como un encoder GRU resume una secuencia en un vector de estado y como el decoder lo expande token a token, sin la complejidad anadida de la atencion.
- Ejercicios de laboratorio sobre teacher forcing: los estudiantes pueden reproducir el bucle de entrenamiento con el split 8.000/92.000 y comparar la perdida con y sin teacher forcing.
- Analisis de representaciones internas: al exponer `model.encoder` y `model.decoder`, se puede extraer el tensor `hidden` de forma `(3, 1, 256)` y visualizar como cambia con la longitud del numero de entrada.
- Prototipado de normalizacion de cifras en coreano: para pipelines internos que necesiten convertir identificadores numericos cortos a texto legible en coreano, siempre que se acepte la tasa de error de un modelo probabilistico pequeno.
- Generacion de datos sinteticos de pares numero-texto: el modelo puede servir como baseline para comparar contra un conversor basado en reglas en tareas de evaluacion de exactitud.
- Estudio de errores por longitud: con la distribucion de datos sesgada hacia 5-10 digitos, es un caso practico para analizar como el desbalance de longitudes afecta a la exactitud por rango.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: inferior a 1 GB en cualquier configuracion; el modelo cabe holgadamente en CPU.
- GPU recomendadas: no requiere GPU. Cualquier GPU consumer (incluso integradas) es suficiente; no tiene sentido usar A100 ni H100.
- Cabe en cualquier GPU consumer y en CPU sin problemas.
- Opciones de despliegue: inferencia directa con PyTorch (`torch` + `huggingface_hub`). No hay soporte publicado para vLLM, llama.cpp, Ollama ni TGI, ya que no es un modelo de lenguaje con formato GGUF ni safetensors estandar.
- Latencia y throughput: no disponibles; por el tamano, la inferencia en CPU es del orden de milisegundos por numero.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| nongaussian/num2kor-gru-seq2seq | No disponible (cientos de miles) | No disponible | Numero a numeral coreano | MIT | Hugging Face |
| Conversores basados en reglas (p. ej. librerias de numeracion coreana) | 0 | No aplica | Numero a numeral coreano | Variable | Multiples |
| Seq2seq GRU con atencion (Bahdanau) | Variable | No disponible | Traduccion generica | Variable | Multiples implementaciones |

No se dispone de datos de rendimiento comparativo publicados para este modelo frente a alternativas.

## Limitaciones y advertencias

- Fuera del rango de entrenamiento (0 a aproximadamente 10.000 millones, maximo 10 digitos) la conversion no es fiable.
- El conjunto de entrenamiento es de solo 8.000 ejemplos, por lo que combinaciones de digitos poco frecuentes pueden producir errores.
- Es un modelo probabilistico, no un conversor basado en reglas: incluso con entradas validas puede generar numerales incorrectos.
- No ha sido validado para uso en produccion; el autor lo declara explicitamente como material educativo.
- Sesgos conocidos: la distribucion de longitudes esta sesgada hacia numeros de 5 a 10 digitos, lo que puede degradar la exactitud en numeros de 1 a 3 digitos.
- La licencia MIT permite uso comercial, pero la ausencia de validacion en produccion desaconseja ese uso.
- El modelo requiere cargar `model.py` del repositorio para instanciar las clases, lo que anade una dependencia de codigo arbitrario al despliegue.

## Enlaces

- Hugging Face: https://huggingface.co/nongaussian/num2kor-gru-seq2seq
- Dataset de origen: https://github.com/hyerica-bdml/class-2026-nlp/tree/main/data
