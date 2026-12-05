# Viv0605101/anlp-a3-transformer

## Resumen

`Viv0605101/anlp-a3-transformer` es un modelo de investigacion publicado en Hugging Face como parte de la asignacion 3 de la asignatura Advanced NLP (ANLP) del IIIT Hyderabad. Se trata de un decodificador de cifrados: recibe texto cifrado y produce el texto en claro correspondiente. No es un modelo de lenguaje generalista, sino un componente especializado con un front end fijo que elimina el flujo de clave y un transformer que reconstruye los caracteres desconocidos a partir del contexto decodificado.

El modelo es deliberadamente pequeno (2.952.998 parametros segun los pesos en safetensors, aunque la model card declara 802.304 parametros, discrepancia probablemente debida a que los tensores incluyen capas auxiliares o buffers contabilizados en el recuento de safetensors). Se entreno durante 2.000 pasos y reporta resultados muy altos en su tarea: 99,17 % de exact match en el split de test y 99,987 % de precision por caracter.

Su relevancia es acotada: sirve como referencia academica de como combinar un preprocesado determinista (tablas de simbolos, eliminacion de keystream) con un transformer pequeno para tareas de traduccion simbolica. No esta pensado para uso en produccion ni para tareas genericas de NLP.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (decodificador de cifrados con front end recurrente fijo) |
| Parametros totales | 2.952.998 (safetensors); la model card declara 802.304 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 8-bit (tag del repo); no se documentan otras |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors, PyTorch (pytorch_model_hub_mixin) |

## Arquitectura y entrenamiento

La arquitectura combina dos etapas. Primero, un front end fijo (no aprendido) que aplica una recurrencia para eliminar el flujo de clave del cifrado y consulta tablas por posicion (`sym_table`) calculadas sobre el split de entrenamiento, que mapean cada simbolo a un token de letra o a un token desconocido. Despues, una red transformer copia los tokens conocidos y rellena los desconocidos usando el contexto ya decodificado. El modelo no aprende la clave criptografica: la clave se elimina mecanicamente en el front end.

El entrenamiento consistio en 2.000 pasos. No se detalla en la informacion disponible el numero de tokens, la composicion del dataset, ni si se aplicaron tecnicas de RLHF o DPO (poco probables en este contexto academico). Existen ramas anteriores del mismo experimento (`rule-inputs` y `step-inputs`) que corresponden a variantes con entradas de candidatos por reglas y con entradas de paso y posicion.

## Capacidades

- Decodificacion de texto cifrado a texto en claro para el esquema de cifrado concreto del experimento.
- Copia exacta de tokens conocidos y reconstruccion contextual de simbolos desconocidos.
- Evaluacion mediante exact match, precision por caracter, precision por palabra y distancia de Levenshtein media.
- No soporta tool calling ni function calling.
- No soporta razonamiento multi-paso ni comportamiento de agente.
- No dispone de capacidades multilingues documentadas.
- No dispone de modo thinking, vision ni audio.
- No es un modelo de chat ni de generacion libre de texto.

## Casos de uso

- Docencia e investigacion en NLP: reproducir el experimento de la asignacion ANLP 3 ejecutando `bash scripts/part1/test_assn.sh`, que descarga el modelo y decodifica el split de test.
- Estudio de hibridos simbolico-neuronales: analizar como un front end determinista (eliminacion de keystream y tablas de simbolos) reduce la carga del transformer a solo rellenar huecos contextuales.
- Benchmark de decodificacion de cifrados: usar los resultados reportados (99,17 % exact match en test) como linea base para comparar variantes con front ends distintos (`rule-inputs`, `step-inputs`).
- Analisis de robustez: medir la degradacion con distancia de Levenshtein (0,115 en test frente a 0,012 en validacion) para estudiar generalizacion fuera del split de entrenamiento.
- Reutilizacion del patron de tablas por posicion: el buffer `sym_table` y el enfoque de mapeo simbolo-a-token pueden adaptarse a otros problemas de sustitucion simbolica con vocabulario cerrado.
- Reproducibilidad academica: verificar los resultados del informe `2024122002_a3.pdf` incluido en el repositorio con el commit a5ab590 del codigo fuente.

## Benchmarks y rendimiento

Resultados reportados en la model card:

| Split | Exact match (%) | Precision por caracter (%) | Precision por palabra (%) | Levenshtein medio |
|---|---|---|---|---|
| Validacion | 99,31 | 99,999 | 99,99 | 0,012 |
| Test | 99,17 | 99,987 | 99,10 | 0,115 |

No se han publicado comparaciones con otros modelos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp32 dado el numero de parametros (unos 12 MB de pesos en fp32 para 3 M de parametros); la variante 8-bit reduce aun mas el consumo.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente (GTX 1650, RTX 3060, RTX 4090); tambien es viable en CPU.
- Cabe holgadamente en cualquier GPU consumer e incluso en entornos sin GPU.
- Opciones de despliegue: PyTorch nativo mediante `pytorch_model_hub_mixin`; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. No se han identificado en la informacion proporcionada modelos comparables de decodificacion de cifrados con front end fijo y transformer pequeno.

## Limitaciones y advertencias

- Modelo de proposito academico: no esta disenado ni validado para uso en produccion.
- Especifico de un esquema de cifrado concreto: el front end asume un keystream eliminable por recurrencia y tablas de simbolos calculadas sobre el split de entrenamiento; no generaliza a otros cifrados sin reentrenar.
- No aprende la clave: si el esquema cambia o el keystream no es eliminable mecanicamente, el enfoque falla.
- Discrepancia en el recuento de parametros entre la model card (802.304) y los safetensors (2.952.998); conviene verificarlo antes de reutilizarlo.
- Licencia no declarada: no hay autorizacion explicita para uso comercial; debe contactarse con el autor.
- Idiomas y contexto no documentados.
- Riesgo de alucinacion en los tokens desconocidos que el transformer rellena por contexto, aunque los resultados reportados muestran una tasa de error muy baja en los splits evaluados.
- Sin soporte documentado de tool calling, agentes ni modo conversacional.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Viv0605101/anlp-a3-transformer
- Codigo y comandos: https://code.iiit.ac.in/advanced-nlp/m26-assignment3-vidvathama.babu (commit a5ab590)
- Informe incluido en el repositorio: `2024122002_a3.pdf`
- Ramas con etapas anteriores: `rule-inputs`, `step-inputs`
