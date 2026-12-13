# Sneezyan123/mamay-math-ucu

## Resumen

Mamay-math-ucu es un adaptador LoRA (PEFT) publicado por el usuario Sneezyan123 sobre el modelo base INSAIT-Institute/MamayLM-Gemma-3-4B-IT-v1.0, una variante de Gemma 3 de 4.000 millones de parametros afinada para instrucciones en ucraniano. El adaptador no modifica los pesos del modelo base: se carga como un delta de bajo rango sobre la columna vertebral de texto Gemma3ForCausalLM, y su funcion es ensenar al modelo a resolver problemas de matematicas de quinto de primaria redactando un pequeno programa en Python cuyo resultado se evalua con una calculadora exacta externa.

El enfoque es de tool use: el modelo no calcula directamente, sino que genera codigo que un interprete restringido ejecuta, lo que elimina errores aritmeticos de la generacion autoregresiva. El adaptador se entreno con QLoRA sobre 1.641 programas autogenerados y verificados por ejecucion, cubriendo 1.048 de los 1.069 problemas del conjunto de entrenamiento de una tarea academica (HW4). El autor reporta una precision de coincidencia exacta del 98,91% (452/457) en una particion estratificada de validacion.

Es relevante como ejemplo de destilacion de comportamiento tool-augmented sobre un modelo pequeno y de licencia abierta, con un coste de entrenamiento minimo y un artefacto de 0,1 GB. Su alcance es muy acotado: dominio matematico de primaria, idioma ucraniano y dependencia de un harness de ejecucion externo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer decoder-only Gemma 3 (Gemma3ForCausalLM, backbone de texto) |
| Parametros totales | Adaptador LoRA de rango 16; el modelo base MamayLM-Gemma-3-4B-IT-v1.0 tiene 4.000 millones de parametros (adaptador: no disponible el recuento exacto) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (heredada del modelo base; no declarada en la model card) |
| Tipos de cuantizacion | Entrenamiento en NF4 (QLoRA); el adaptador se distribuye en safetensors; cuantizaciones de inferencia no declaradas |
| Idiomas soportados | Ucraniano (uk) |
| Licencia | Gemma (Gemma Terms of Use) |
| Formato de pesos | safetensors (adaptador PEFT/LoRA); requiere el modelo base por separado |

## Arquitectura y entrenamiento

El adaptador se aplica sobre el backbone de texto de Gemma 3 en su variante de 4.000 millones de parametros, un transformer decoder-only con atencion por ventanas deslizantes e interpolacion de RoPE posicional propia de la familia Gemma 3. El entrenamiento fue un SFT con QLoRA en cuantizacion NF4, rango 16, alpha 32, learning rate 1e-4, 2 epocas y batch efectivo de 4x4, calculando la perdida unicamente sobre los tokens del programa generado, no sobre el enunciado ni el prompt.

Los datos de entrenamiento son 1.641 programas Python escritos por el propio modelo base (dos muestras por problema, temperatura 0,7) y filtrados por ejecucion: solo se conservaron aquellos cuyo resultado calculado coincidia con la respuesta de referencia. Una segunda ronda incorporo demostraciones para los problemas no resueltos y sustituciones de numeros entre problemas con enunciado similar, rechazando los programas que fallaban esas comprobaciones. No se usaron otros modelos ni problemas sinteticos, y las particiones de validacion y test quedaron excluidas del entrenamiento. La innovacion principal no esta en la arquitectura sino en el pipeline de verificacion por ejecucion, que convierte la correccion aritmetica en una propiedad comprobable del dataset.

## Capacidades

- Generacion de programas Python de calculo a partir de un enunciado matematico en ucraniano, con el resultado asignado a una variable `answer`.
- Razonamiento aritmetico exacto delegado en una calculadora externa (herramienta de ejecucion restringida), lo que evita errores de calculo del propio modelo.
- Tool use estructurado: el modelo emite codigo que un harness externo ejecuta y devuelve.
- Resolucion de problemas de matematicas de nivel de quinto de primaria, organizados por habilidades (skill_title) en el prompt.
- Capacidades generales de generacion de texto, instruccion y conversacion heredadas del modelo base MamayLM-Gemma-3-4B-IT-v1.0.
- Capacidades multilingues limitadas al ucraniano en el dominio entrenado; no se declaran otras lenguas para esta tarea.
- No se declaran capacidades de vision, audio, thinking mode ni agentes multi-paso mas alla del bucle generar-ejecutar.

## Casos de uso

- Tutoria matematica en ucraniano: el modelo recibe el enunciado y devuelve un programa que la calculadora ejecuta, permitiendo mostrar al alumno tanto el codigo como el resultado exacto sin errores de redondeo.
- Generacion de ejercicios resueltos verificados: en un pipeline educativo se puede generar el programa, ejecutarlo y descartar automaticamente las respuestas que no pasen la comprobacion, obteniendo un banco de problemas con solucion garantizada.
- Evaluacion automatica de respuestas: dado un problema y una respuesta candidata, el adaptador produce el programa de referencia y el harness compara resultados de forma exacta.
- Prototipado de asistentes tool-augmented: sirve como ejemplo reproducible de como un modelo de 4.000 millones de parametros puede delegar el calculo en una herramienta en lugar de intentar aritmetica directa.
- Investigacion en destilacion de comportamiento: util para estudiar como el filtrado por ejecucion de programas autogenerados mejora la fiabilidad de un adaptador pequeno con pocos datos.
- Integracion en entornos educativos de bajo coste: al ser un adaptador de 0,1 GB sobre un modelo de 4.000 millones, puede desplegarse en una unica GPU de consumo con cuantizacion del base.
- Generacion de codigo Python elemental como subproducto: los programas generados son fragmentos cortos y ejecutables que pueden reutilizarse como material didactico de programacion.

## Benchmarks y rendimiento

| Metrica | Resultado | Conjunto |
|---|---|---|
| Precision de coincidencia exacta (adaptador) | 452/457 (98,91%) | Particion estratificada de validacion, n=457, semilla 42, 30% por habilidad |
| Precision con tres ejemplos recuperados y prompt de herramienta largo (adaptador) | 456/457 | Misma particion |
| Precision con tres ejemplos recuperados y prompt de herramienta largo (modelo base) | 456/457 | Misma particion |

No se han publicado resultados de benchmarks estandar (MMLU, GSM8K, HumanEval) en la informacion disponible. Las cifras anteriores son resultados locales de coincidencia exacta reportados por el autor, no comparables directamente con benchmarks publicos.

## Requisitos de hardware

- El adaptador pesa aproximadamente 0,1 GB; el modelo base de 4.000 millones de parametros requiere su propia VRAM.
- Inferencia en fp16/bf16 del base: en torno a 8-9 GB de VRAM, viable en RTX 4090 (24 GB), RTX 4080 (16 GB) y GPUs de 12 GB con cuantizacion.
- Inferencia en cuantizacion 4 bits del base: aproximadamente 3-4 GB de VRAM, cabe en GPUs de consumo como RTX 3060 (12 GB), RTX 4060 Ti (16 GB) o incluso en 8 GB con margen ajustado.
- GPUs de datacenter (A100, H100) no son necesarias para inferencia; solo tendrian sentido para reentrenar el adaptador o servir muchas peticiones concurrentes.
- Despliegue: PEFT sobre transformers para cargar el adaptador; vLLM o TGI para servir el base con el adaptador si el soporte de LoRA esta disponible; llama.cpp u Ollama requieren fusionar el adaptador en el base y convertir a GGUF.
- Latencia y throughput: no disponibles. Al ser un modelo de 4.000 millones, la generacion de programas cortos es rapida en GPU de consumo, pero el coste real incluye la ejecucion del harness de calculadora.
- Requisito critico: hace falta un entorno de ejecucion de Python restringido (la `src/tool.py` del repositorio de la tarea) para que el modelo funcione como se espera.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Mamay-math-ucu (este adaptador) | LoRA sobre base de 4B | No disponible | Tool use con calculadora, ucraniano, matematicas de primaria | Gemma | Hugging Face, 0 descargas |
| MamayLM-Gemma-3-4B-IT-v1.0 (base) | 4B | No disponible | Instrucciones en ucraniano, sin tool use especifico | Gemma | Hugging Face (INSAIT-Institute) |
| Gemma 3 4B IT (Google) | 4B | No disponible en la informacion proporcionada | Instrucciones generales, multimodal en la familia Gemma 3 | Gemma | Hugging Face, ampliamente usado |

No se dispone de datos de benchmarks comparables entre estos modelos en la informacion proporcionada; la unica comparacion directa es la de la particion de validacion local, donde el adaptador y el base alcanzan 456/457 con el prompt largo y ejemplos recuperados.

## Limitaciones y advertencias

- Alcance muy restringido: solo matematicas de quinto de primaria en ucraniano; fuera de ese dominio el adaptador no aporta ninguna ventaja sobre el base.
- Dependencia total del harness: sin la calculadora externa y el prompt exacto, el modelo no garantiza resultados correctos; el propio autor indica que el codigo generado debe tratarse como no confiable.
- Riesgo de ejecucion insegura: el modelo emite codigo Python que se ejecuta; es imprescindible usar un interprete restringido y aislado para evitar ejecucion arbitraria.
- Sesgos: no se documentan analisis de sesgo; al entrenarse solo con datos autogenerados por el base, puede heredar y amplificar los sesgos de este.
- Riesgo de alucinacion: el filtrado por ejecucion reduce errores aritmeticos, pero no elimina interpretaciones erroneas del enunciado ni programas que fallen en casos no vistos.
- Limitacion de datos: el entrenamiento cubre 1.048 de 1.069 problemas del conjunto de entrenamiento; el rendimiento en problemas fuera de esa distribucion no esta medido.
- Licencia Gemma: el uso comercial esta sujeto a los Gemma Terms of Use, que imponen restricciones y obligaciones de atribucion; conviene revisarlas antes de desplegar en produccion.
- Madurez: 0 descargas y 0 likes en el momento de la consulta, sin validacion externa independiente; las cifras de precision son locales y reportadas por el autor.
- Idiomas: solo se declara ucraniano; el rendimiento en castellano u otras lenguas no esta evaluado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Sneezyan123/mamay-math-ucu
- Modelo base: https://huggingface.co/INSAIT-Institute/MamayLM-Gemma-3-4B-IT-v1.0
- Repositorio de la tarea (referenciado en la model card como homework repository, con `src/tool.py`): no disponible como URL en la informacion proporcionada
- Paper, blog o demo adicionales: no disponibles en la informacion proporcionada
