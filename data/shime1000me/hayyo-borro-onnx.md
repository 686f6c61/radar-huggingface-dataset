# Shime1000me/hayyo-borro-onnx

## Resumen

hayyo-borro-onnx es una conversion a ONNX con cuantizacion INT8 del modelo de reconocimiento automatico del habla badrex/Ethio-ASR-multilingual-94M, desarrollado originalmente por Badr M. Abdullah y el equipo de Ethio-ASR. Se trata de un modelo de aproximadamente 94 millones de parametros basado en AfriHuBERT (una variante de HuBERT orientada a lenguas africanas) y orientado a transcripcion ASR multilingue para idiomas etiopes.

El repositorio, publicado por Shime1000me el 30 de diciembre de 2026, ocupa aproximadamente 0,1 GB y no incluye pipeline declarado, licencia explicita, idiomas listados ni descargas o likes. Su interes practico radica en que ofrece el modelo en formato ONNX cuantizado a INT8, lo que facilita su despliegue en entornos de inferencia sin necesidad de frameworks de deep learning completos y reduce el requisito de memoria frente al modelo original en precision completa.

La informacion disponible sobre el modelo es muy limitada: la model card es un aviso breve que apunta al modelo original y advierte de que debe tratarse como CC BY-NC-SA 4.0 hasta confirmacion, lo que implica restricciones para uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | HuBERT / AfriHuBERT (transformer encoder para ASR) |
| Parametros totales | 94M (segun el nombre del modelo original) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | INT8 (ONNX) |
| Idiomas soportados | no disponibles (el modelo original se describe como multilingue para idiomas etiopes) |
| Licencia | no disponible en el repo; el autor remite a la model card original y sugiere tratar como CC BY-NC-SA 4.0 |
| Formato de pesos | ONNX cuantizado a INT8 |

## Arquitectura y entrenamiento

La arquitectura subyacente es HuBERT, un modelo de representaciones de voz auto-supervisado basado en transformer, concretamente en la variante AfriHuBERT empleada por Ethio-ASR para lenguas africanas. El modelo tiene aproximadamente 94 millones de parametros y esta orientado a tareas de reconocimiento automatico del habla (transcripcion de audio a texto).

No hay informacion disponible en la fuente proporcionada sobre volumen de datos de entrenamiento, composicion del dataset, tecnicas de ajuste (RLHF, DPO u otras) ni innovaciones tecnicas adicionales. La unica intervencion documentada en este repositorio es la conversion a formato ONNX y su cuantizacion a INT8 a partir del checkpoint original badrex/Ethio-ASR-multilingual-94M.

## Capacidades

- Reconocimiento automatico del habla (ASR): transcripcion de audio a texto, capacidad principal del modelo.
- Soporte multilingue: el modelo original se denomina multilingue, aunque no se detalla que idiomas concretos cubre.
- Ejecucion via ONNX Runtime: al estar en formato ONNX cuantizado a INT8, puede ejecutarse en entornos compatibles con ONNX sin dependencias de frameworks especificos.
- No hay informacion disponible sobre tool calling, function calling, capacidades de agente, razonamiento multi-paso, vision, audio generativo o modo thinking.

## Casos de uso

- Transcripcion de audio en aplicaciones moviles o de borde: el formato ONNX INT8 reduce el peso del modelo a decenas de megabytes, lo que permite integrarlo en apps nativas o dispositivos con recursos limitados usando ONNX Runtime.
- Servicios de transcripcion para idiomas etiopes: el modelo original esta disenado para lenguas africanas, por lo que puede emplearse en pipelines de subtitulado o indexacion de audio en esos idiomas.
- Procesamiento por lotes en servidores sin GPU: la cuantizacion INT8 y ONNX facilitan la inferencia en CPU con menor huella de memoria, adecuada para tareas de transcripcion offline.
- Integracion en pipelines de datos: al ser un modelo ligero (94M), puede encadenarse con otros componentes (diarizacion, postprocesado de texto) en flujos ETL de audio.
- Prototipado y evaluacion de ASR de bajo coste: util para investigadores que quieran probar un ASR multilingue ligero sin desplegar infraestructura pesada.
- Sistemas de accesibilidad: transcripcion de voz a texto en herramientas de accesibilidad para idiomas cubiertos por el modelo original.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 94M de parametros en INT8 el peso de los pesos ronda las decenas de MB, por lo que la huella en memoria es baja.
- GPU recomendadas: no disponible; por tamano, cualquier GPU consumer moderna (por ejemplo, RTX 3060 o superior) seria mas que suficiente, y probablemente tambien GPU integradas.
- Cabe en GPU consumer: si, previsiblemente en practicamente cualquier GPU consumer, dado el tamano reducido del modelo.
- Opciones de despliegue: ONNX Runtime (formato nativo del repo); no se documentan otras opciones como vLLM, llama.cpp, Ollama o TGI, que en general no estan orientadas a modelos ASR de este tipo.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| hayyo-borro-onnx | 94M | no disponible | ONNX INT8 | no disponible (sugerida CC BY-NC-SA 4.0) | Hugging Face |
| badrex/Ethio-ASR-multilingual-94M | 94M | no disponible | no disponible | ver model card original | Hugging Face |
| Otros modelos HuBERT/AfriHuBERT | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento para establecer una comparativa cuantitativa con alternativas de la misma categoria.

## Limitaciones y advertencias

- Informacion muy escasa: la model card no detalla idiomas, licencia definitiva, datos de entrenamiento ni metricas, lo que dificulta evaluar su idoneidad en produccion.
- Licencia restrictiva: el autor advierte de tratar el modelo como CC BY-NC-SA 4.0 hasta confirmacion, lo que prohibe el uso comercial y exige atribucion y compartir igual.
- Riesgo de alucinacion y errores de transcripcion: como todo modelo ASR, puede producir transcripciones incorrectas, especialmente con audio ruidoso o acentos no representados.
- Incertidumbre sobre idiomas: aunque el original se denomina multilingue, no se especifica la cobertura real de lenguas.
- Cuantizacion INT8: la conversion a INT8 puede introducir perdida de precision frente al modelo original en precision completa; no hay evaluacion documentada del impacto.
- Sin pipeline declarado: no se indica la tarea exacta en los metadatos de Hugging Face, por lo que la integracion requiere revisar el modelo original.
- Sin mantenimiento evidente: 0 descargas y 0 likes en el momento de la consulta, sin historial de actualizaciones relevante.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Shime1000me/hayyo-borro-onnx
- Modelo original: https://huggingface.co/badrex/Ethio-ASR-multilingual-94M
- Licencia sugerida: https://creativecommons.org/licenses/by-nc-sa/4.0/
