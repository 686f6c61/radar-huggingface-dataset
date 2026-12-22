# U-IA/fi-teste-html-500k

## Resumen

Fi-teste-html-500k es un modelo experimental de generacion de texto desarrollado por U-IA, disenado como prueba de concepto de la arquitectura de la familia Fi. Con apenas 492.983 parametros de red (537.352 en los metadatos del Hub), su proposito es generar paginas HTML simples de presentacion (menu, seccion destacada, recursos, planes y pie de pagina) a partir de un nombre proporcionado por el usuario.

El modelo combina una red transformer pequena (5 capas recorridas dos veces, anchura d=144, GQA 4:1, embedding factorizado de rango 16 amarrado con la salida) con un mecanismo denominado "engrama": una tabla externa de n-gramas de 2 a 4 con hasta 10 tokens siguientes por contexto (2.106 contextos, 12,8 kB) que se consulta en cada paso de decodificacion. Segun el autor, este componente eleva la tasa de paginas HTML completas y validas del 54,7% al 90,6%.

Es relevante como caso de estudio de arquitecturas diminutas con memoria n-gram externa, no como herramienta de produccion: el entrenamiento completo requirio 2,46 millones de tokens sinteticos y 66 segundos en una GPU T4. El modelo esta etiquetado en portugues (pt) y se distribuye bajo licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer pequeno con engrama externo de n-gramas (2-4-gramas) |
| Parametros totales | 537.352 (metadatos Hub); 492.983 parametros de red segun la model card |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos en safetensors, sin cuantizaciones publicadas) |
| Idiomas soportados | Portugues (pt) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La red tiene 5 capas recorridas dos veces en bucle, anchura d=144, atencion con GQA en proporcion 4:1, embedding factorizado de rango 16 amarrado con la capa de salida, hyper-connections, canon conv, QK-norm, RoPE y FFN con activacion ReLU². El vocabulario es un BPE propio de 1.024 tokens. El componente diferencial es el engrama: una tabla de 2 a 4-gramas con hasta 10 tokens siguientes por contexto (2.106 contextos, 12,8 kB) que queda fuera de los parametros de la red y se consulta en cada paso de generacion.

El entrenamiento utilizo 2,46 millones de tokens 100% sinteticos, generados por un generador propio de plantillas de pagina (12 nombres, 6 colores, tema claro u oscuro y secciones variadas). El proceso completo duro 66 segundos en una GPU T4 en Kaggle. No se menciona RLHF, DPO ni datos de terceros. La model card reporta que el engrama mejora la proporcion de paginas completas y validas del 54,7% (misma red sin engrama) al 90,6%.

## Capacidades

- Generacion de una pagina HTML de presentacion con estructura fija: menu, seccion destacada, recursos, planes y pie de pagina.
- Insercion del nombre proporcionado por el usuario en la etiqueta `<title>`.
- Generacion de estilos CSS basicos incluidos en la propia pagina.
- Ejecucion en CPU sin GPU.
- Generacion de texto autoregresiva con vocabulario BPE de 1.024 tokens.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No comprende instrucciones en lenguaje natural: no interpreta peticiones en texto.
- Capacidad multilingue limitada al portugues y al vocabulario fijo del generador de entrenamiento.

## Casos de uso

- Estudio de arquitecturas diminutas: analizar el efecto de una tabla de n-gramas externa (engrama) sobre una red de menos de 500.000 parametros, comparando la tasa de HTML valido con y sin el componente (90,6% frente a 54,7%).
- Docencia y demostracion de entrenamiento: replicar el pipeline completo (2,46 millones de tokens sinteticos, 66 segundos en una T4) para ilustrar el ciclo de vida de un modelo de lenguaje desde la generacion de datos hasta la inferencia.
- Pruebas de infraestructura de despliegue: validar pipelines de carga de safetensors con `torch`, `tokenizers` y `numpy` en entornos sin GPU, usando un modelo de tamano despreciable.
- Generacion de plantillas HTML de relleno: producir esqueletos de pagina de presentacion para prototipos visuales rapidos, sustituyendo despues el nombre interno por el deseado mediante busqueda y reemplazo.
- Investigacion sobre memoria externa en LLM: experimentar con tablas de n-gramas como mecanismo complementario a la atencion, midiendo su impacto en la coherencia estructural de la salida.
- Benchmark de referencia para modelos minimos: usar sus 492.983 parametros y su tasa de exito del 90,6% como linea base en comparaciones de eficiencia de arquitecturas pequenas.

## Benchmarks y rendimiento

| Metrica | Con engrama | Sin engrama (misma red) |
|---|---|---|
| Pagina HTML completa y valida | 90,6% | 54,7% |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 10 MB en fp32, dado que el modelo tiene menos de 540.000 parametros y el engrama ocupa 12,8 kB.
- GPU recomendadas: ninguna en concreto; el autor indica que funciona en CPU. Cualquier GPU consumer (RTX 3060, RTX 4090) es sobrada.
- Cabe en cualquier GPU consumer y en CPU de gama baja.
- Opciones de despliegue: el autor proporciona un script `exemplo.py` con `torch`, `tokenizers`, `safetensors` y `numpy`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. El entrenamiento completo duro 66 segundos en una T4.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Fi-teste-html-500k (U-IA) | 492.983 de red (537.352 en Hub) | No disponible | Apache 2.0 | Hugging Face, 22 descargas |
| Modelos de la coleccion Testes de u.ai | No disponible | No disponible | No disponible | Hugging Face |
| Modelos n-gram / plantilla HTML de proposito general | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos suficientes para establecer comparativas cuantitativas con alternativas de la misma categoria.

## Limitaciones y advertencias

- Solo genera un tipo de pagina: la estructura del generador de entrenamiento. No entiende peticiones en texto como "haz una web de panaderia".
- El nombre proporcionado solo se inserta en `<title>`; dentro de la pagina suele aparecer uno de los 12 nombres vistos en entrenamiento (por ejemplo, "Brisa"), que debe sustituirse manualmente con busqueda y reemplazo.
- Puede repetir secciones, por ejemplo dos bloques de "Recursos".
- Modelo experimental declarado explicitamente como "no es un producto" por el autor; no debe usarse para crear sitios reales.
- Entrenado exclusivamente con datos sinteticos de un generador propio; no hay datos de terceros, lo que limita su generalizacion.
- Longitud de contexto no documentada, lo que impide planificar usos con entradas largas.
- Riesgo de alucinacion estructural: se limita a la plantilla aprendida y no valida el HTML generado.
- Licencia Apache 2.0 permite uso comercial, pero el modelo no esta pensado para produccion.
- Vocabulario BPE de solo 1.024 tokens y un unico idioma (portugues).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/U-IA/fi-teste-html-500k
- Repositorio de la coleccion Testes de u.ai: no disponible
- Paper o blog tecnico: no disponible
- Demo o espacio asociado: no disponible
