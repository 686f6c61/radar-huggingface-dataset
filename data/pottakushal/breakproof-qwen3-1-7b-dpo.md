# PottaKushal/breakproof-qwen3-1.7b-dpo

## Resumen

BreakProof es un adaptador LoRA entrenado con DPO sobre Qwen3-1.7B, publicado por PottaKushal. Su propósito es actuar como agente especializado en reconciliación de libros contables: identifica por qué dos ledgers no cuadran, propone una corrección y la verifica antes de que una persona la apruebe. El adaptador está pensado para funcionar junto al framework de agente y los prompts del repositorio del autor, no como un modelo de chat generalista.

Se distribuye como adaptador PEFT en safetensors (0,1 GB) sobre el modelo base Qwen/Qwen3-1.7B, lo que permite cargarlo con `PeftModel.from_pretrained` sin duplicar los pesos completos. La licencia es Apache 2.0, heredada de Qwen3-1.7B, y el repositorio no declara pipeline ni lista de idiomas.

El dato más relevante es su evaluación sobre 400 rupturas sintéticas: en 100 casos de test, una ejecución del adaptador resolvió correctamente el 99,0 % con un 1,2 % de acciones erróneas, frente al 78,0 % y 9,9 % de un sistema basado solo en reglas. El propio autor advierte que se trata de una de sus mejores ejecuciones de ocho y que los documentos son plantillas sintéticas, muy lejos de ledgers reales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre un transformer de Qwen3-1.7B |
| Parametros totales | No disponible para el adaptador (0,1 GB en repo); el modelo base Qwen3-1.7B declara 1,7 mil millones |
| Parametros activos | No aplica (no es un MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (heredada del modelo base) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (adaptador PEFT); libreria PEFT |
| Modelo base | Qwen/Qwen3-1.7B |

## Arquitectura y entrenamiento

El artefacto es un adaptador LoRA sobre Qwen3-1.7B, ajustado con DPO (Direct Preference Optimization) tras la fase LoRA, según indica el nombre del repositorio y la model card. No se documentan hiperparámetros de LoRA (rango, alpha, módulos objetivo), composición del dataset de preferencias ni número de pasos.

El entrenamiento se apoya en datos sintéticos generados por el propio autor: rupturas de libros contables con documentos plantilla. La model card reporta ocho ejecuciones de entrenamiento cuyos resultados varían entre el 81,0 % y el 99,8 % de rupturas resueltas correctamente, lo que evidencia una alta sensibilidad a la semilla o a la configuración. El adaptador está diseñado para operar dentro de un formato de tool calling concreto definido en el repositorio de GitHub; fuera de ese esquema de herramientas no se garantiza su comportamiento.

## Capacidades

- Razonamiento multi-paso sobre discrepancias entre dos ledgers contables.
- Identificación de la causa raíz de una ruptura (diferencia detectada entre conjuntos de registros).
- Propuesta de acción correctiva estructurada en un formato de herramienta.
- Verificación previa de la corrección propuesta antes de devolverla a aprobación humana.
- Uso en un bucle de agente con tool calling restringido a las herramientas del repositorio.
- Salida orientada a aprobación humana (human-in-the-loop), no autónoma.
- No se documentan capacidades de visión, audio, generación de código general ni multilingüismo más allá de lo que herede del base.

## Casos de uso

- Conciliación contable semiautomática: el agente compara dos ledgers exportados y, dado un conjunto de discrepancias, señala la causa probable y emite una propuesta de ajuste que un contable revisa y aprueba.
- Auditoría de cierres mensuales: integrar el agente en el pipeline de cierre para detener el flujo cuando dos extractos no cuadren y registrar la explicación generada como parte de la pista de auditoría.
- Triaje de alertas de conciliación bancaria: procesar lotes de rupturas sintéticas o de formato homogéneo y clasificar cuáles son errores de deduplicación, de importe o de fecha, reduciendo el trabajo manual respecto a reglas fijas.
- Preprocesado de migraciones de ERP: al migrar un libro a otro sistema, usar el agente para explicar diferencias entre el libro origen y el destino antes de consolidar.
- Generación de casos de prueba sintéticos: el repositorio incluye un generador de rupturas; el adaptador puede usarse como oráculo para validar nuevas reglas del generador o del propio sistema.
- Validación de reglas de negocio: ejecutar el adaptador sobre cientos de rupturas de test para comparar su precisión con la del motor de reglas existente (78,0 % en la evaluación del autor) antes de adoptar uno u otro.
- Prototipos de copiloto para contabilidad: cargar el adaptador sobre Qwen3-1.7B en una estación de trabajo con GPU de consumo y ofrecer explicaciones asistidas dentro del flujo del contable.

## Benchmarks y rendimiento

Resultados reportados por el autor sobre 400 rupturas sintéticas (se muestran los 100 casos de test):

| Sistema | Resueltas correctamente | Acciones erróneas |
|---|---|---|
| Este adaptador | 99,0 % | 1,2 % |
| Mediana de ocho ejecuciones de entrenamiento | 97,8 % | 1,2 % |
| Solo reglas | 78,0 % | 9,9 % |

Rango de resueltas correctamente entre las ocho ejecuciones: 81,0 % a 99,8 %. El autor indica explícitamente que el 99,0 % corresponde a una de las mejores ejecuciones y que todos los datos son sintéticos con documentos plantilla. No se han publicado resultados de benchmarks generales (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. El adaptador ocupa 0,1 GB en disco, pero la inferencia requiere cargar Qwen3-1.7B completo; en fp16 rondaría los 3,4 GB de pesos, por lo que es una estimación orientativa y no un dato publicado.
- GPU recomendadas: no disponibles. Cualquier GPU con al menos ~4-8 GB de VRAM debería poder ejecutar el modelo base en cuantización reducida; no se han publicado mediciones con GPU concretas (A100, H100, RTX 4090, etc.).
- Cabida en GPU de consumo: previsiblemente sí en tarjetas de gama media (por el tamaño del base, 1,7 B), aunque el autor no aporta datos.
- Opciones de despliegue: carga mediante `AutoModelForCausalLM.from_pretrained("Qwen/Qwen3-1.7B")` + `PeftModel.from_pretrained`. No se documentan configuraciones para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se han documentado comparativas con otros adaptadores o modelos en la información disponible. El único punto de comparación aportado es el sistema basado únicamente en reglas (78,0 % de acierto, 9,9 % de acciones erróneas) frente al 99,0 % / 1,2 % de este adaptador en el conjunto sintético de evaluación.

| Modelo | Parametros | Contexto | Licencia | Estado |
|---|---|---|---|---|
| BreakProof (adaptador LoRA sobre Qwen3-1.7B) | 1,7 B base + adaptador | No disponible | Apache 2.0 | Publicado en HF |
| Sistema de reglas (referencia del autor) | No aplica | No aplica | Segun el repo | Referencia de comparacion |
| Otros adaptadores comparables | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Los resultados se han medido exclusivamente sobre rupturas sintéticas con documentos plantilla; el autor advierte que los ledgers reales son más ruidosos y su precisión en producción será previsiblemente menor.
- La variabilidad entre ejecuciones de entrenamiento es amplia (81,0 % a 99,8 %); el resultado destacado del 99,0 % es una de las mejores ejecuciones, no el comportamiento medio.
- El adaptador está entrenado para un formato de tool calling concreto; fuera del framework del repositorio puede degradarse o producir salidas no conformes.
- Riesgo de alucinación: al ser un modelo pequeño (1,7 B) y entrenado sobre plantillas, puede generar explicaciones plausibles pero incorrectas sobre discrepancias poco habituales; el diseño exige aprobación humana precisamente por este motivo.
- No se declara endpoint de inferencia, pipeline ni idiomas soportados en la ficha de Hugging Face; no se garantiza el funcionamiento en idiomas distintos al inglés sin verificación.
- El repositorio no tiene descargas ni likes al momento de la publicación, lo que limita la evidencia de uso por terceros.
- Licencia Apache 2.0: compatible con uso comercial, pero el autor recomienda usar el agente y los prompts del repositorio junto con el adaptador.
- No se documentan sesgos conocidos por parte del autor; al heredar el modelo base Qwen3-1.7B, habrá que auditar los sesgos de dicho modelo por separado.

## Enlaces

- Hugging Face: https://huggingface.co/PottaKushal/breakproof-qwen3-1.7b-dpo
- Repositorio de código, generador de datos y evaluación: https://github.com/PottaKushal/breakproof
- Modelo base: https://huggingface.co/Qwen/Qwen3-1.7B
