# SZLHOLDINGS/salad-ring-ouro-l17

## Resumen

`salad-ring-ouro-l17` es un repositorio de Hugging Face publicado por SZLHOLDINGS (organización que se identifica como "SZL Holdings estate") con licencia Apache 2.0. La model card lo etiqueta explícitamente como `szl-kind:card-only`, es decir, un repositorio de documentación y configuración sin pesos servibles. La auditoría interna del autor (LAP105, 6 de diciembre de 2026) confirma que el repositorio contiene 12 archivos y ningún archivo de pesos en el árbol recursivo.

El propósito declarado es servir como ficha de inventario dentro de una jerarquía interna de modelos ("estate model") del autor, con un estado "STAGED / NO WEIGHT FILES AT AUDIT" pendiente de la cola secuencial de entrenamiento en GPU de dicha organización. Por tanto, no existe arquitectura publicada, ni datos de entrenamiento, ni capacidades observables que evaluar.

Su relevancia para un lector externo es, por tanto, nula desde el punto de vista técnico: no hay un modelo ejecutable, y el propio autor advierte que `from_pretrained` fallará y que no debe citarse como modelo ejecutable. Se incluye en esta ficha para dejar constancia formal del estado del arte del repositorio y evitar que se catalogue erróneamente como un modelo descargable.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parámetros totales | no disponible |
| Parámetros activos | no disponible (no hay indicios de que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible (no hay archivos de pesos) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | no disponible (0,0 GB de contenido en el repositorio; la auditoría no encuentra archivos de pesos) |

## Arquitectura y entrenamiento

No se ha publicado información sobre la arquitectura del modelo. La model card no menciona tipo de red (transformer, MoE, SSM o híbrida), número de parámetros, composición del dataset, volumen de tokens de entrenamiento ni si se aplicaron técnicas de alineación como RLHF o DPO. El único dato de proceso es que la finalización está prevista, según el autor, en una "cola secuencial de entrenamiento en GPU" documentada en el repositorio `SZLHOLDINGS/wave-logs`, cuya existencia no ha podido verificarse en la información disponible.

Tampoco se describen innovaciones técnicas de ningún tipo. El registro LAP105 de auditoría indica que el repositorio contiene 12 archivos, sin archivos de pesos, con 0 descargas en el momento de la auditoría (el autor aclara que las descargas cero son esperadas en repositorios internos de linaje, herramientas y canarios). Los diferenciales internos del repositorio (`szl-estate`, `salad-ring`, `szl-kind:card-only`, `szl-audit:2026-12-21`) son etiquetas de gestión interna, no parámetros técnicos.

## Capacidades

- No se describen capacidades de generación de texto, razonamiento, código, matemáticas ni visión.
- No hay constancia de soporte de tool calling ni function calling.
- No hay constancia de capacidades de agente ni de razonamiento multietapa.
- No hay constancia de capacidades multilingües (el campo de idiomas está vacío).
- El único comportamiento documentado es negativo: invocar `from_pretrained` sobre el repositorio falla porque faltan los archivos de pesos, y el autor pide expresamente que no se interprete ese fallo como un problema de instalación.
- Este comportamiento está marcado con la etiqueta `szl-kind:card-only` y el aviso LAP281, que describe el repositorio como un marcador de posición de solo ficha.

## Casos de uso

- Inventario y trazabilidad documental: el repositorio sirve como registro interno de linaje de artefactos del autor, indexado mediante las etiquetas `szl-estate` y `salad-ring`, con sello de gobernanza asociado al dataset `SZLHOLDINGS/commander-bridge`.
- Auditoría de estado de pesos: permite verificar mediante creación de un script que recorra el árbol de archivos que un repositorio no contiene pesos (12 archivos, 0 archivos de pesos), lo que resulta útil como ejemplo de auditoría de integridad en pipelines de catálogo de modelos.
- Evaluación de licencias y clasificación: el campo `license: apache-2.0` y las etiquetas de tipo permiten practicar ejercicios de filtrado automático de un catálogo de modelos por licencia y por categoría antes de desplegar nada.
- Señal para sistemas de enrutamiento de modelos: un agente que consulte repositorios de Hugging Face puede usar etiquetas como `szl-kind:card-only` o la ausencia de archivos `.safetensors` o `.gguf` para descartar candidatos sin intentar descargarlos.
- Pruebas de manejo de errores en cliente: el fallo garantizado de `from_pretrained` sirve como caso de prueba de rutas de error en código que consume la API del Hub.
- Ejemplo pedagógico de model cards: la ficha muestra una divulgación explícita de ausencia de pesos y la corrección de una ficha por auditoría, lo que puede usarse para ilustrar buenas prácticas de transparencia documental.

No es adecuado como caso de uso la inferencia, el ajuste fino ni ninguna tarea de procesamiento de lenguaje, porque no existen pesos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

La auditoría LAP105 no reporta métricas y el autor declara explícitamente que no se hacen afirmaciones de sustitución contra hechos ("no placeholder claims"). Tampoco hay datos de latencia o throughput.

## Requisitos de hardware

- VRAM estimada para inferencia: no determinable, al no existir pesos ni especificación de tamaño.
- GPU recomendadas: no disponibles.
- Compatibilidad con GPU de consumo: no aplicable, puesto que no hay artefacto ejecutable.
- Opciones de despliegue: ninguna operativa. No hay formatos `safetensors` ni `GGUF` publicados, por lo que las rutas habituales (vLLM, llama.cpp, Ollama, TGI y transformadores) no pueden cargar el repositorio.
- Latencia y throughput estimados: no disponibles.
- Almacenamiento: el tamaño reportado del repositorio es de 0,0 GB, coherente con la ausencia de pesos.

## Comparativa con modelos similares

No hay modelos comparables disponibles, porque `salad-ring-ouro-l17` no expone parámetros, contexto, rendimiento ni pesos. La tabla siguiente resume los campos que se compararían si el modelo llegase a publicarse:

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| salad-ring-ouro-l17 | no disponible | no disponible | no disponible | Apache 2.0 | solo ficha, sin pesos |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Ausencia total de pesos: la auditoría recursiva del árbol de archivos no encontró ningún archivo de pesos; `from_pretrained` falla por diseño.
- El propio autor pide no citar el repositorio como modelo ejecutable y remitirse al índice de familia para artefactos reales.
- Estado "STAGED": la finalización depende de una cola interna de entrenamiento en GPU y no hay fecha comprometida ni evidencia verificable de progreso en la información disponible.
- No hay información sobre sesgos, riesgos de alucinación, cobertura de idiomas ni límites de contexto que evaluar.
- Aunque la licencia es Apache 2.0, permiso sobre el cual permitiría uso comercial, no hay material sobre el que ejercerlo; cualquier uso comercial queda de facto bloqueado por la ausencia de artefacto.
- Las etiquetas de gobernanza (`szl-audit:2026-12-21`) y los enlaces de gobernanza remiten a recursos internos de la organización; su contenido no ha podido verificarse.
- Riesgo de confusión en catálogos automáticos: el repositorio puede aparecer en búsquedas del Hub como un modelo más y ser citado erróneamente por herramientas de terceros.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/SZLHOLDINGS/salad-ring-ouro-l17
- Índice de gobernanza citado en la model card: https://huggingface.co/datasets/SZLHOLDINGS/commander-bridge
- Fuente de registro citada por el autor: https://github.com/szl-holdings
- Receipt de auditoría citado (`SZLHOLDINGS/wave-logs`, ruta `mesh/2026-12-06/ouroboros/lap105-model-audit/`): no se ha facilitado URL directa verificable.
