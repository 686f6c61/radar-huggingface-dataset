# ruhaan-shah-kashyap/Finnvest-AI

## Resumen

Finnvest-AI es un proyecto independiente y en desarrollo por ruhaan-shah-kashyap para entrenar desde cero un modelo de lenguaje orientado a educación financiera. Su creador planea integrarlo en Finnvest, una aplicación desarrollada junto a Soren Rezvani, aunque el entrenamiento y publicación del modelo se realizan de forma separada.

El repositorio en Hugging Face no publica especificaciones técnicas: no se dispone de arquitectura, número de parámetros, longitud de contexto, datos de entrenamiento ni resultados de evaluación. Las únicas etiquetas visibles son `region:us`, sin licencia ni idiomas declarados, y el autor describe el trabajo como «work in progress».

Su relevancia actual es limitada: se trata de una iniciativa de desarrollo temprano, sin pesos documentados ni métricas publicadas, por lo que no es evaluable como alternativa a modelos consolidados de dominio financiero. Puede resultar útil como referencia para quienes sigan proyectos independientes de entrenamiento desde cero, pero no para uso en producción.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | no disponible |

## Arquitectura y entrenamiento

La model card no describe la arquitectura (transformer, MoE, híbrida, SSM, etc.), el volumen de tokens de entrenamiento, la composición del corpus ni si se han aplicado técnicas de alineación como RLHF o DPO. El autor solo indica que el modelo se entrena desde cero con fines de educación financiera y que el proyecto continúa en desarrollo.

No hay información pública sobre innovaciones técnicas, pipeline de tokenización, estrategia de preentrenamiento o ajuste, ni sobre la procedencia de los datos utilizados. Tampoco se detalla si existe algún proceso de evaluación intermedia o de filtrado de datos financieros.

## Capacidades

- Generación de texto en el ámbito de educación financiera: el autor declara ese objetivo, pero no documenta capacidades verificables.
- Soporte de tool calling y function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible; no se declaran idiomas.
- Modo de razonamiento extendido (etiquetas think), visión o audio: no disponible.

## Casos de uso

- Educación financiera en la aplicación Finnvest: el modelo se concibe como motor de respuestas explicativas sobre conceptos financieros dentro de Finnvest, siempre que se publiquen pesos y documentación de calidad.
- Soporte educativo en conversaciones básicas: podría emplearse en diálogos explicativos sobre ahorro, inversión o presupuestos si se documenta su comportamiento y se evalúa su fiabilidad.
- Prototipos de asistentes financieros para desarrollo: útil como banco de pruebas en entornos de laboratorio donde el equipo controle el modelo y valide cada respuesta.
- Investigación sobre entrenamiento desde cero: puede servir como ejemplo reproducible de un pipeline propio de preentrenamiento en un dominio vertical, si el autor publica configuraciones y recetas.
- Integración en servicios de la propia aplicación: una vez terminado el desarrollo, podría desplegarse detrás de la API de Finnvest para responder consultas frecuentes de usuarios.
- Evaluación comparativa de modelos de dominio: si se publican benchmarks, podría usarse como referencia para medir el coste/beneficio de entrenar desde cero frente a ajustar modelos generalistas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; no se conoce el número de parámetros ni el formato de pesos.
- GPU recomendadas: no disponible.
- Viabilidad en GPU de consumo: no disponible.
- Opciones de despliegue (vLLM, llama.cpp, Ollama, TGI, etc.): no disponible; no se publican pesos en formatos estándar.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Finnvest-AI | no disponible | no disponible | no disponible | Repositorio Hugging Face sin pesos documentados |
| Alternativas de dominio financiero | no disponible | no disponible | no disponible | no disponible |

No se conocen modelos comparables documentados en la información proporcionada.

## Limitaciones y advertencias

- Estado del proyecto: el autor lo describe explícitamente como «work in progress»; no hay garantías de completitud ni de soporte.
- Ausencia de licencia declarada: sin licencia explícita, el uso comercial y la redistribución no están autorizados de forma clara.
- Ausencia de idiomas declarados: no se puede asumir soporte multilingüe ni calidad en castellano.
- Riesgo de alucinación: en un dominio financiero, cualquier respuesta sin evaluación puede contener afirmaciones incorrectas con apariencia plausible; no debe usarse como asesoramiento financiero.
- Sin benchmarks ni evaluación: no existen métricas que permitan estimar fiabilidad, sesgos o calidad.
- Sesgos: no documentados; al tratarse de un entrenamiento desde cero, los sesgos de los datos fuente son desconocidos.
- Sin pesos ni formatos publicados: la integración en producción no es viable con la información disponible.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/ruhaan-shah-kashyap/Finnvest-AI
- Aplicación Finnvest (GitHub): https://github.com/ruhaan-shah-kashyap/Finnvest
