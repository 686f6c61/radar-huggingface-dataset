# yunfengwang/Hand-Dyck-9M

## Resumen
Hand-Dyck-9M es un transformer de 9.411.200 parametros disenado por yunfengwang para una unica tarea: completar cadenas de parentesis balanceados (lenguaje de Dyck con los simbolos `()`, `[]`, `{}` y `<>`). No es un modelo de proposito general: es un experimento de "construccion analitica" en el que los tensores se escriben directamente por programa siguiendo un algoritmo conocido, sin entrenamiento por gradiente ni lectura de parametros de Qwen.

La arquitectura es un `Qwen3ForCausalLM` estandar con vocabulario de 132 tokens a nivel de caracter y solo 170.164 parametros no nulos (el resto son ceros). En una evaluacion local greedy sobre el subconjunto BBH Dyck Languages igualo 250 de 250 completaciones exactas, la misma puntuacion obtenida con una configuracion de 599,66M de parametros.

Es relevante como demostracion de que un transformer puede implementar un algoritmo de pila con pesos mayoritariamente vacios, y como referencia metodologica para investigacion sobre modelos de lenguaje escritos a mano. No debe interpretarse como evidencia de capacidad linguistica general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal `Qwen3ForCausalLM` (implementacion `eager` recomendada) |
| Parametros totales | 9.411.200 (170.164 no nulos) |
| Parametros activos | No es MoE; no aplica |
| Longitud de contexto | 1024 tokens, incluyendo salida y caracteres especiales |
| Tipos de cuantizacion | No disponible (el autor indica que los pesos deben mantenerse en FP32; la baja precision no esta validada) |
| Idiomas soportados | No disponible (vocabulario de 132 tokens a nivel de caracter; la tarea es simbolica, no linguistica) |
| Licencia | Apache-2.0 |
| Formato de pesos | Safetensors (libreria `transformers`) |

## Arquitectura y entrenamiento
Se trata de un transformer causal denso con la configuracion de `Qwen3ForCausalLM`, pero con vocabulario reducido a 132 tokens de caracter. Los pesos se generan de forma analitica por un script (`compile_model.py`) usando `numpy`, `tokenizers` y `safetensors`: no hay entrenamiento por gradiente ni ajuste fino, y no se leen parametros de modelos Qwen ni ejemplos de test.

El autor suministra el algoritmo de balanceo de parentesis que el modelo debe representar. La mayor parte de los 9,41M de parametros son ceros, por lo que el numero de parametros no refleja la complejidad del calculo implementado. El autor senala que la precision FP32 y un escalado RMS correcto son determinantes en cadenas largas, y que ni la baja precision ni todas las longitudes de entrada estan validadas.

## Capacidades
- Completado de cadenas de parentesis balanceados con los cuatro tipos de delimitador (`()`, `[]`, `{}`, `<>`) a partir de un prefijo valido.
- Generacion autoregresiva token a token con decodificacion greedy recomendada.
- Integracion con `AutoTokenizer.apply_chat_template` y API estandar de `transformers`.
- Compatible con text-generation-inference y endpoints compatibles segun las etiquetas del Hub.
- No hay capacidad multilingue, de codigo general, de tool calling ni de razonamiento multi-paso.

## Casos de uso
- Validacion sintetica de modelos escritos a mano: sirve como banco de pruebas para verificar que un transformer generado por script reproduce exactamente un algoritmo conocido.
- Pruebas de unidad de infraestructura de inferencia: con 9,41M de parametros y contexto de 1024 tokens permite validar pipelines de transformers, safetensors y servidores de inferencia en muy poco tiempo.
- Investigacion sobre interpretabilidad: al conocer la logica implementada, se pueden medir activaciones internas y circuitos que realizan el apilamiento de delimitadores.
- Experimentos de eficiencia con modelos dispersos: permite estudiar el coste real de un modelo con 170.164 pesos no nulos frente a 9,41M declarados.
- Verificacion de precision numerica: el autor documenta diferencias entre FP32 y precision baja en cadenas largas, lo que lo hace util para pruebas de reproducibilidad numerica.
- Docencia sobre lenguajes de Dyck y transitividad de automatas: muestra brevemente como un modelo causal puede aprender una gramatica declarada de forma explicita.
- Generacion de datos de prueba para evaluaciones de razonamiento algoritmico: convertido en componente de un benchmark sintetico de balanceo de parentesis.

## Benchmarks y rendimiento
La model card informa de un unico resultado, evaluacion greedy local sobre el subconjunto BBH Dyck Languages, sin comparacion con otros modelos publicos:

| Tarea | Version 9,41M | Version 599,66M |
|---|---|---|
| BBH Dyck Languages (exact match) | 250/250 | 250/250 |

No se han publicado resultados de benchmarks en la informacion disponible para el resto de evaluaciones.

## Requisitos de hardware
- VRAM: con 9,41M de parametros en FP32 (32 bits), el almacenamiento de pesos ronda los 38 MB; la huella total depende de la libreria, el tokenizador y la ventana activada hasta 1024 tokens.
- GPU recomendadas: no requiere GPU dedicada; funciona en CPU en condiciones normales. Cualquier GPU consumer (RTX 3060 o superior, o incluso integradas) es mas que suficiente.
- Opciones de despliegue: inferencia directa con `transformers` (version 4.57.6 con PyTorch 2.8 segun el autor) y `attn_implementation="eager"`; compatible con text-generation-inference y endpoints compatibles. No hay conversion a GGUF ni soporte documentado en llama.cpp u Ollama.
- Latencia y throughput: no disponible; al ser un modelo de 9,41M de parametros y generacion de pocas decenas de tokens por peticion, cabe esperar latencias muy bajas en CPU, pero no hay cifras publicadas.

## Comparativa con modelos similares
La informacion disponible no identifica modelos comparables en la misma categoria de "transformer analiticamente construido para lenguajes de Dyck". El propio autor compara dos configuraciones del mismo experimento:

| Modelo | Parametros | Contexto | Resultado Dyck BBH | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Hand-Dyck-9M | 9.411.200 (170.164 no nulos) | 1024 tokens | 250/250 | Apache-2.0 | Hugging Face |
| Hand-Dyck-599M | 599,66M | No disponible | 250/250 | Apache-2.0 | No publicada como repo independiente en la informacion disponible |

## Limitaciones y advertencias
- Modelo de una sola tarea: solo completa prefijos validos con `()`, `[]`, `{}` y `<>`. No responde a lenguaje natural ni a otros alfabetos.
- Alucinacion: si se le dan prefijos invalidos o caracteres fuera del conjunto permitido, su comportamiento no esta documentado.
- Precision: el autor advierte que FP32 y un escalado RMS correcto son necesarios para cadenas largas; los pesos no deben cuantizarse sin validacion.
- Contexto: limite de 1024 tokens incluyendo la salida y los caracteres especiales.
- Idiomas: no disponible; el vocabulario de 132 tokens a nivel de caracter no soporta texto general.
- Escala de parametros: la cifra de 9,41M incluye masivamente ceros y no debe leerse como capacidad del modelo.
- Licencia Apache-2.0: permite uso comercial, pero el autor no ofrece garantias ni validacion fuera del subconjunto BBH evaluado.
- No esta afiliado al equipo de Qwen.

## Enlaces
- [Repositorio en Hugging Face: yunfengwang/Hand-Dyck-9M](https://huggingface.co/yunfengwang/Hand-Dyck-9M)
- [Subconjunto BBH Dyck Languages, BIG-Bench-Hard](https://github.com/suzgunmirac/BIG-Bench-Hard/blob/main/bbh/dyck_languages.json)
- [Investigacion sobre modelos de lenguaje escritos a mano, Vals AI](https://www.vals.ai/research/hand-built-language-model)
