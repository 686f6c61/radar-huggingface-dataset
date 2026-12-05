# tysirai/ABINet-STR

## Resumen

ABINet-STR es un modelo de reconocimiento de texto en escena (scene text recognition, STR), es decir, la tarea de transcribir el texto que aparece en fotografias e imagenes naturales. Lo publica el usuario tysirai en Hugging Face como un modelo alojado (hosted) dentro de su plataforma TysirAI, y es una conversion del modelo ABINet original descrito en el articulo "Read Like Humans: Autonomous, Bidirectional and Iterative Language Modeling for Scene Text Recognition" (Fang et al., CVPR 2021, arXiv:2103.06495).

El modelo no es un LLM ni un modelo generativo de texto: es un reconocedor de imagenes que recibe una imagen y devuelve una etiqueta de texto. Su interes tecnico reside en la arquitectura ABINet, que combina un modelo visual con un modelo de lenguaje autonomo, bidireccional e iterativo para corregir las predicciones visuales, imitando la forma en que los humanos leen. Esta pensado para integrarse en pipelines de OCR y extraccion de texto.

El repositorio contiene unicamente pesos en formato safetensors (37.049.405 parametros, unos 0,1 GB) y una interfaz minima de entrada/salida. Se distribuye bajo licencia Apache-2.0 para codigo y pesos, aunque la licencia de los datos de entrenamiento figura como desconocida. No tiene descargas ni likes en el momento de redactar esta ficha.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ABINet (vision + modelo de lenguaje autonomo, bidireccional e iterativo) |
| Parametros totales | 37.049.405 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de reconocimiento de texto, no generativo) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (predice 94 caracteres: letras en mayuscula y minuscula, digitos y puntuacion) |
| Licencia | Apache-2.0 (codigo y pesos); datos de entrenamiento: desconocida |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

ABINet sigue el planteamiento del articulo de CVPR 2021: un modelo visual que extrae caracteristicas de la imagen y un modelo de lenguaje que opera de forma autonoma sobre la secuencia de caracteres, combinando ambas senales de manera bidireccional e iterativa. El modelo de lenguaje refina progresivamente la prediccion visual, de modo que la salida final se corrige con el contexto linguistico aprendido. La model card indica que la version publicada por TysirAI corresponde al ABINet del release de PARSeq, reentrenado alli sobre datos reales, con tres refinamientos del modelo de lenguaje y la fusion correspondiente.

Los datos de entrenamiento declarados son COCO-Text, RCTW17, Uber-Text, ArT, LSVT, MLT19, ReCTS, TextOCR y OpenVINO, todos en split de entrenamiento. No se especifica el numero de tokens ni el volumen exacto de imagenes, ni si hubo etapas de ajuste fino adicionales. La model card menciona que los pesos se convirtieron desde el release original de PARSeq y que las salidas se verificaron contra la implementacion original con un conjunto de fidelidad (`fidelity`) con tolerancias atol=0 y rtol=0 para la salida `text:labels`, lo que indica una comprobacion de equivalencia numerica estricta.

## Capacidades

- Reconocimiento de texto en escena a partir de una imagen de entrada.
- Prediccion de cadenas de hasta 94 caracteres (letras en mayuscula y minuscula, digitos y puntuacion).
- Correccion linguistica de la prediccion visual mediante el modelo de lenguaje interno (refinamiento iterativo).
- Procesamiento por lotes: la interfaz declara la salida como `Text(B) [text]`, es decir, un lote de B imagenes.
- Integracion mediante la libreria `tysirai` con carga desde `hf://tysirai/ABINet-STR@v1`.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni modo de pensamiento: no es un modelo conversacional.
- No tiene capacidades de vision general mas alla del reconocimiento de texto.
- Capacidades multilingues: no documentadas; el inventario de 94 caracteres sugiere un alcance limitado a alfabeto latino con digitos y puntuacion.

## Casos de uso

- Digitalizacion de documentos escaneados: el modelo recibe recortes de lineas de texto y devuelve la transcripcion, adecuado por su entrenamiento en datasets de escena como RCTW17 y ReCTS, que incluyen texto de documentos y carteles.
- Extraccion de matricula o rotulos en imagenes de trafico: la combinacion de modelo visual y linguistico ayuda a corregir caracteres ambiguos en placas y senales.
- Lectura de carteles y senalizacion en fotografia urbana: el entrenamiento sobre ArT, LSVT y MLT19, centrados en texto en escena multilingue, lo hace apropiado para este tipo de imagenes.
- Procesamiento por lotes en pipelines de OCR: la interfaz acepta un lote de imagenes y devuelve un lote de etiquetas, lo que permite integrarlo en un servicio de extraccion masiva.
- Indexacion de texto en imagenes para motores de busqueda: transcribir el texto de miniaturas y capturas para alimentar un indice de busqueda.
- Verificacion de calidad en digitalizacion: comparar la transcripcion del modelo con la de otro motor de OCR para detectar discrepancias en documentos criticos.
- Preprocesado para tareas posteriores de NLP: convertir imagenes con texto en cadenas que se pasen a un modelo de lenguaje o a un analizador.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo documenta la fidelidad respecto al modelo original (salidas identicas con atol=0 y rtol=0 sobre el conjunto `fidelity`), sin cifras de exactitud, MMLU, HumanEval, GSM8K ni metricas propias de STR como exactitud por palabra o por caracter.

## Requisitos de hardware

- VRAM estimada: con 37 millones de parametros, los pesos en fp32 ocupan unos 148 MB; en fp16, unos 74 MB. La VRAM real dependera del tamano de lote y de la resolucion de las imagenes de entrada, no disponible en la informacion proporcionada.
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM deberia ser suficiente para inferencia en lote pequeno; una A100 o H100 no son necesarias para este tamano de modelo.
- Cabe en GPU de consumo: si, practicamente cualquier GPU de consumo moderna (por ejemplo, GTX 1650, RTX 3060, RTX 4090) puede alojarlo.
- Opciones de despliegue: la model card solo documenta la libreria `tysirai`; no se mencionan vLLM, llama.cpp, Ollama ni TGI, y al no ser un modelo de lenguaje estos motores no aplican directamente.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ABINet-STR (tysirai) | 37,0 M | no aplica | STR | Apache-2.0 (pesos); datos desconocidos | Hugging Face, via `tysirai` |
| ABINet original (FangShancheng) | no disponible | no aplica | STR | no comercial (segun la model card) | GitHub, pesos en release de PARSeq |
| PARSeq (baudm) | no disponible | no aplica | STR | Apache-2.0 (codigo) | GitHub y pesos en releases |

La comparativa se limita a la familia ABINet/PARSeq porque no se dispone de datos de otros reconocedores en la informacion proporcionada. La diferencia clave frente al ABINet original es la licencia: la model card indica que el codigo original de ABINet es para uso no comercial, mientras que esta conversion declara Apache-2.0 para pesos y codigo.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto libre, no razona y no admite instrucciones; solo transcribe texto de imagenes.
- Alcance de caracteres limitado a 94 simbolos (letras latinas en ambos casos, digitos y puntuacion); no se documenta soporte para alfabetos no latinos como cirilico, arabe o CJK.
- La licencia de los datos de entrenamiento figura como desconocida, lo que puede ser un riesgo legal en produccion aunque los pesos se declaren Apache-2.0.
- La model card advierte de que el codigo ABINet original (strhub/models/abinet) esta bajo licencia de FangShancheng/ABINet para fines no comerciales y no fue portado; conviene revisar la procedencia antes de un uso comercial.
- Riesgo de alucinacion: el modelo de lenguaje interno puede corregir en exceso y producir palabras plausibles que no aparecen en la imagen, especialmente con texto borroso o de baja resolucion.
- Sin datos de benchmarks publicados: no se puede estimar su exactitud real en dominios concretos sin evaluarlo.
- El repositorio tiene cero descargas y cero likes, y fue creado y actualizado en la misma fecha; no hay evidencia de uso en produccion ni de mantenimiento.
- La interfaz depende de la libreria `tysirai`, no de transformers ni de otras librerias estandar, lo que limita la portabilidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tysirai/ABINet-STR
- Paper ABINet (arXiv): https://arxiv.org/abs/2103.06495
- Codigo original PARSeq: https://github.com/baudm/parseq
- Pesos originales ABINet: https://github.com/baudm/parseq/releases/download/v1.0.0/abinet-1d1e373e.pt
- Codigo original ABINet (FangShancheng): https://github.com/FangShancheng/ABINet
