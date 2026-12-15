# uzeresearch/FableDistill-Bilge-9B-Reasoning-Max-v1.0-LoRA

## Resumen

FableDistill-Bilge-9B-Reasoning-Max-v1.0-LoRA es un adaptador LoRA experimental desarrollado por Uze Research sobre el modelo base BILGEM-AI/Bilge-9B-base, un modelo de 9.000 millones de parametros de la familia Bilge impulsada por TUBITAK BILGEM. El adaptador se orienta a razonamiento avanzado, resolucion de problemas matematicos, generacion y depuracion de codigo y seguimiento estructurado de instrucciones.

El repositorio contiene unicamente los pesos del adaptador LoRA (rango 16, alpha 32, dropout 0,05) en formato safetensors, con un tamano aproximado de 0,2 GB. Para la inferencia es imprescindible cargar el modelo base Bilge-9B y aplicar el adaptador mediante la libreria PEFT. El autor indica que el ajuste fino se realizo sobre datos atribuidos a Claude Fable 5.1 Max, aunque la procedencia del dataset y los permisos de redistribucion no estan verificados.

Su relevancia es limitada pero informativa: se trata de un checkpoint experimental con muy poca traccion (28 descargas, 2 likes en el momento de la consulta), sin benchmarks publicados y con advertencias explicitas del propio autor sobre la procedencia de los datos de entrenamiento. Resulta util como ejemplo de adaptacion LoRA sobre un modelo soberano turco, pero no como opcion de produccion sin evaluacion independiente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (adaptador LoRA sobre BILGEM-AI/Bilge-9B-base) |
| Parametros totales | No disponible (modelo base de clase 9B; el adaptador LoRA ocupa ~0,2 GB) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (el adaptador se distribuye en safetensors; la cuantizacion depende del modelo base) |
| Idiomas soportados | No disponible |
| Licencia | bilge-community-1.0 (TUBITAK Bilge Community License Agreement v1.0) |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

Datos adicionales del adaptador: rango LoRA 16, alpha 32, dropout 0,05, version 1.0.

## Arquitectura y entrenamiento

El repositorio no contiene un modelo completo, sino un adaptador LoRA de bajo rango (r=16, alpha=32, dropout=0,05) disenado para aplicarse sobre el modelo base Bilge-9B. La arquitectura subyacente corresponde al transformer del modelo Bilge-9B-base, cuyos detalles internos (numero de capas, dimensiones, mecanismo de atencion, contexto maximo) no se documentan en la informacion disponible.

El autor declara que el ajuste fino se realizo sobre datos atribuidos a Claude Fable 5.1 Max, sin especificar numero de tokens, composicion del dataset, ni si hubo fases de RLHF o DPO. No se describe ninguna innovacion tecnica adicional (decodificacion especulativa, atencion lineal, etc.). El propio autor advierte que la procedencia del dataset y los permisos de redistribucion no estan verificados, y que no se reclama equivalencia con Claude ni con otros modelos propietarios.

## Capacidades

- Generacion de texto en el marco del modelo base Bilge-9B.
- Razonamiento analitico avanzado (objetivo declarado del adaptador).
- Resolucion de problemas matematicos.
- Generacion y depuracion de codigo.
- Seguimiento estructurado de instrucciones.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible de forma explicita.
- Capacidades multilingues: no disponibles (idiomas no especificados).
- Capacidades especiales (modo thinking, vision, audio): no disponibles.

## Casos de uso

- Prototipado de razonamiento matematico: el adaptador puede aplicarse sobre Bilge-9B para experimentar con resolucion de problemas matematicos en entornos de investigacion, siempre que se valide la calidad de las respuestas frente a un modelo de referencia.
- Generacion de codigo en entornos de desarrollo internos: puede integrarse en un pipeline de PEFT + transformers para asistir en tareas de generacion y depuracion de codigo, aunque requiere evaluacion previa por la ausencia de benchmarks.
- Investigacion sobre adaptadores LoRA de bajo rango: sirve como caso de estudio reproducible de ajuste fino con r=16 y alpha=32 sobre un modelo soberano de 9B.
- Evaluacion comparativa de modelos soberanos: util para equipos que quieran medir el impacto de un adaptador de razonamiento sobre Bilge-9B frente al modelo base sin ajustar.
- Educacion y experimentacion academica: adecuado para cursos o talleres sobre PEFT, ya que el codigo de carga es minimo y el adaptador pesa ~0,2 GB.
- Base para futuros ajustes: el adaptador puede servir como punto de partida para experimentos adicionales de fine-tuning sobre la misma familia Bilge, siempre respetando la licencia comunitaria.

No se recomienda su uso en produccion sin una evaluacion independiente de calidad, seguridad y cumplimiento de la licencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor indica explicitamente que no hay resultados independientes y que no se reclama equivalencia con Claude ni con otros modelos propietarios.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; al tratarse de un adaptador sobre un modelo de clase 9B, el requisito dominante es el del modelo base (tipicamente 18-20 GB en fp16, o menos con cuantizacion de 8 o 4 bits, aunque estos valores no estan confirmados en la informacion proporcionada).
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible; depende del modelo base Bilge-9B y de la cuantizacion aplicada.
- Opciones de despliegue: transformers + PEFT (unico flujo documentado en la model card). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables de la misma categoria ni datos de rendimiento que permitan establecer una comparativa rigurosa.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles.
- Riesgo de alucinacion: el autor advierte que el modelo puede generar informacion incorrecta o poco fiable y recomienda verificacion humana.
- Limitaciones de contexto o idioma: no disponibles; los idiomas soportados no estan especificados.
- Restricciones de licencia: el modelo base esta sujeto a la TUBITAK Bilge Community License Agreement v1.0; los derechos de autor del modelo Bilge original permanecen en TUBITAK. Es necesario revisar los archivos LICENSE y NOTICE del repositorio antes de cualquier uso comercial o redistribucion.
- Procedencia de datos: el autor reconoce que la procedencia del dataset de ajuste fino y los permisos de redistribucion no estan verificados, y que deben confirmarse antes de una redistribucion publica.
- Ausencia de benchmarks: no hay resultados independientes que respalden las capacidades declaradas.
- Estado experimental: el propio autor lo describe como experimental y sin afiliacion con TUBITAK, TUBITAK BILGEM ni Anthropic.
- Requiere el modelo base: el adaptador no es autonomo; sin BILGEM-AI/Bilge-9B-base no puede ejecutarse.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/uzeresearch/FableDistill-Bilge-9B-Reasoning-Max-v1.0-LoRA
- Modelo base: https://huggingface.co/BILGEM-AI/Bilge-9B-base
- Licencia oficial Bilge: https://bilge.gov.tr/license
