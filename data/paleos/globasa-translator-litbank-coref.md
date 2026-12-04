# Paleos/globasa-translator-litbank-coref

## Resumen

`Paleos/globasa-translator-litbank-coref` es una exportación a ONNX del modelo `compnet-renard/bert-base-cased-literary-coref-v2`, un sistema de resolución de correferencia para inglés literario entrenado sobre el corpus LitBank. El autor, Paleos, no entrena ni ajusta pesos: únicamente convierte los pesos originales a formato ONNX para poder ejecutarlos en el navegador mediante `onnxruntime-web`, dentro de su traductor Globasa (inglés → globasa) en un modo opcional llamado "LitBank".

El problema que resuelve es concreto: identificar cadenas de menciones (quién es *he*, *she* o *it* en un texto) para que el traductor elija correctamente los pronombres en globasa. Sin esta información, la traducción de pronombres entre lenguas con sistemas distintos de género y referencia es ambigua. El modelo es relevante como ejemplo de despliegue de correferencia en cliente, sin servidor, con cuantización int8 solo de pesos y una factorización del scoring que evita construir tensores de spans × spans en el navegador.

Arquitectura basada en BERT base (encoder de 12 capas, 768 dimensiones ocultas, ~110 M de parámetros), con cabezas específicas para inicio y fin de mención, de pares y de antecedente. El contexto efectivo se limita a ventanas de 128 wordpieces, y el conjunto de pesos ocupa 123 MB en int8.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BERT base (encoder transformer) con cabezas de correferencia factorizadas (inicio/fin de mención, inicio/fin de par, inicio/fin de antecedente) |
| Parametros totales | ~110 M (heredados de bert-base-cased; no se indica cifra exacta en la model card) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | ventanas de hasta 128 wordpieces por segmento |
| Tipos de cuantizacion | int8 solo de pesos (weight-only int8); se rechazó int8 dinámico; existen pesos fp32 de referencia en el modelo base |
| Idiomas soportados | inglés (en) |
| Licencia | MIT (pesos); datos LitBank CC BY 4.0; inferencia basada en Tibert, GPL-3.0; port JS GPL-3.0 |
| Formato de pesos | ONNX (segmentos `coref.bert.onnx.000`–`.002`, `coref.heads.onnx`, constantes `coref.consts.f32`, vocabulario `coref.vocab.txt`, manifiesto `coref.json`) |

## Arquitectura y entrenamiento

El modelo es un encoder BERT base (bert-base-cased) sobre el que se añaden seis proyecciones por palabra: inicio y fin de mención, inicio y fin de par, e inicio y fin de antecedente. El scoring está factorizado de modo que el navegador nunca construye una matriz de spans × spans; en su lugar se calculan las proyecciones por palabra y se combinan con las constantes (sesgos, vectores de salida y proyecciones de buckets de distancia) descritas en `coref.json`.

El entrenamiento original corresponde a `compnet-renard/bert-base-cased-literary-coref-v2`, ajustado sobre LitBank, un corpus anotado de correferencia en inglés literario (Bamman, Popat y Shen, 2019; Bamman, Lewke y Mansoor, 2020). Esta exportación no entrena ni ajusta: convierte los pesos originales. La inferencia sigue la lógica de Tibert (CompNet). La decisión técnica destacable es el uso de int8 solo de pesos: se descartó int8 dinámico porque alteraba las cadenas en 871 de 1.025 documentos de prueba, mientras que int8 solo de pesos solo las altera en 11.

## Capacidades

- Resolución de correferencia en inglés literario: agrupa menciones en cadenas que indican a qué entidad se refieren pronombres y sintagmas.
- Identificación de menciones (inicio y fin) y de relaciones antecedente–anáfora dentro de una ventana de 128 wordpieces.
- Ejecución en navegador mediante `onnxruntime-web`, sin servidor ni backend Python.
- Integración en un pipeline de traducción inglés → globasa para desambiguar pronombres.
- No incluye generación de texto, razonamiento general, código, matemáticas, visión ni audio.
- No soporta tool calling ni function calling.
- No está diseñado para razonamiento multi-paso ni comportamiento de agente.
- Multilingüe: no; solo inglés como entrada.

## Casos de uso

- Traducción automática inglés → globasa con pronombres correctos: el traductor consulta las cadenas de correferencia para decidir qué pronombre globasa corresponde a cada *he*, *she* o *it* del texto fuente.
- Traducción en el navegador sin servidor: el modelo se ejecuta con `onnxruntime-web` en el cliente, lo que permite procesar texto sin enviar datos a un backend y con la privacidad que ello implica.
- Procesamiento de textos literarios: LitBank está anotado sobre narrativa, por lo que el modelo encaja en análisis de relatos, cuentos y novelas donde las cadenas de menciones son largas y los pronombres abundan.
- Preprocesado para resumen o extracción de entidades en narrativa: las cadenas de correferencia permiten agrupar menciones de un mismo personaje antes de pasarlas a otro módulo.
- Herramientas de lectura asistida: resaltar a qué entidad se refiere cada pronombre en un capítulo, útil para lectores o para estudiar estilo literario.
- Evaluación comparativa de correferencia: sirve como referencia reproducible en ONNX para comparar con implementaciones Python (Tibert, spaCy, etc.) en las mismas ventanas de 128 wordpieces.
- Prototipos de traducción con recursos limitados: al ocupar 123 MB en int8 y ejecutarse en cliente, encaja en aplicaciones web o extensiones sin infraestructura de GPU.

## Benchmarks y rendimiento

La model card no publica métricas estándar de correferencia (CoNLL F1, MUC, B³, CEAFe). Sí documenta comprobaciones del script de exportación sobre 1.025 documentos (frases de desarrollo en inglés y capítulos de *The Time Machine*, en las ventanas que usa el navegador):

| Comprobacion | Resultado |
|---|---|
| Pipeline factorizado frente a Tibert | mismas cadenas salvo en 7 documentos (todos con más de 350 spans, donde el padding de Tibert depende del orden de desempate) |
| int8 solo de pesos frente a fp32 | cambia las cadenas en 11 de 1.025 documentos |
| `onnxruntime-web` (JS) frente a `onnxruntime` (Python) | misma salida en los 1.025 documentos |
| Memoria pico en perfil móvil | 0,96 GB para un capítulo de 4.184 palabras |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible; además, esas métricas no aplican a una tarea de correferencia.

## Requisitos de hardware

- VRAM/RAM estimada: los pesos int8 ocupan 123 MB; el pico de memoria medido en perfil móvil es de 0,96 GB para un capítulo de 4.184 palabras, incluyendo activaciones y buffers.
- GPU recomendadas: no requiere GPU; está pensado para CPU y para `onnxruntime-web` en navegador (WebAssembly/WebGPU según configuración).
- Cabe en cualquier GPU de consumo y en hardware móvil; no necesita A100 ni H100.
- Opciones de despliegue: `onnxruntime-web` (caso previsto), `onnxruntime` en Python, y cualquier runtime compatible con ONNX. No se distribuye en GGUF ni en formato para llama.cpp u Ollama.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Formato |
|---|---|---|---|---|---|
| `Paleos/globasa-translator-litbank-coref` | ~110 M | 128 wordpieces | correferencia en inglés literario | MIT (pesos) | ONNX int8 |
| `compnet-renard/bert-base-cased-literary-coref-v2` | ~110 M | 512 tokens (BERT estándar) | correferencia en inglés literario | MIT | safetensors/PyTorch |
| Tibert (CompNet) | ~110 M (BERT base) | según configuración | correferencia en inglés literario | GPL-3.0 | PyTorch |
| `bert-base-cased` (Google) | ~110 M | 512 tokens | encoder general | Apache 2.0 | safetensors/PyTorch |

La diferencia principal frente al modelo base es el formato (ONNX int8 frente a PyTorch fp32) y la factorización del scoring para navegador; el modelo base conserva la ventana estándar de BERT (512 tokens) frente a las ventanas de 128 wordpieces de esta exportación.

## Limitaciones y advertencias

- Solo inglés: no procesa otros idiomas, y su uso en el traductor Globasa se limita al lado inglés.
- Ventana corta: 128 wordpieces por segmento; las cadenas que cruzan ventanas pueden romperse o resolverse de forma inconsistente.
- Dominio literario: entrenado sobre LitBank; su rendimiento en otros registros (técnico, jurídico, conversacional) no está documentado.
- Sensible al orden de desempate en documentos con más de 350 spans, donde difiere de Tibert.
- La cuantización int8 solo de pesos altera las cadenas en 11 de 1.025 documentos frente a fp32; en producción conviene validar con el corpus propio.
- Riesgo de errores en pronombres ambiguos o cadenas largas; el traductor puede propagar una correferencia incorrecta al texto globasa.
- Licencias mixtas: los pesos son MIT, pero la inferencia sigue Tibert (GPL-3.0) y el port JS es GPL-3.0 y no está en este repositorio; un uso comercial debe revisar la compatibilidad de la cadena completa.
- Los datos LitBank son CC BY 4.0, con obligación de atribución si se redistribuyen derivados.
- Sin pipeline declarado en Hugging Face y sin métricas estándar publicadas; no debe asumirse un F1 de correferencia concreto.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: ecosistema mínimo, poca validación externa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Paleos/globasa-translator-litbank-coref
- Modelo base: https://huggingface.co/compnet-renard/bert-base-cased-literary-coref-v2
- Repositorio fuente (script de exportación y port JS): https://github.com/Palaeos/GlobasaLexiTools
- Tibert (CompNet): https://github.com/CompNet/Tibert
- onnxruntime-web: https://onnxruntime.ai/
- LitBank (Bamman, Popat y Shen, 2019; Bamman, Lewke y Mansoor, 2020): referencia citada en la model card, sin URL explícita en la información disponible.
