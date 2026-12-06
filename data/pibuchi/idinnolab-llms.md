# pibuchi/IDINNOLAB-LLMS

## Resumen

IDINNOLAB-LLMS (publicado internamente como iknowyou-LLM v2) es un adaptador LoRA en coreano especializado en la definicion de estrategias de diseno y en la gestion de programas publicos de apoyo al diseno. Lo desarrolla el usuario de Hugging Face pibuchi y se distribuye como un adaptador PEFT que se aplica sobre modelos base de la familia Llama y Mi:dm, no como un modelo completo con pesos propios.

El modelo aborda un nicho muy concreto: transformar descripciones de situacion de negocio, pain points de usuario y condicionantes de proyecto en problemas nucleares bien delimitados, alternativas estrategicas comparadas y planes de ejecucion con criterios de aceptacion. La version v2 no introduce un reentrenamiento: reutiliza los mismos pesos del adaptador y anade documentacion de evaluacion de preferencia interna y material de referencia publico.

Su relevancia es limitada fuera de ese dominio. El repositorio ocupa 0,2 GB, no declara licencia, no publica resultados de benchmarks estandar y su unico dato de evaluacion es un A/B interno de preferencia humana (53,2 % de victorias del modelo ajustado frente al base en 141 juicios validos). Es util como referencia de adaptacion LoRA vertical en coreano, no como modelo generalista.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre transformers decoder-only; modelo base no especificado en la model card |
| Parametros totales | No disponible (el repositorio contiene solo los pesos del adaptador, 0,2 GB) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible; las evaluaciones internas se realizaron con respuestas de 1.024 tokens |
| Tipos de cuantizacion | No disponible (al ser un adaptador, la cuantizacion depende del modelo base) |
| Idiomas soportados | Coreano (ko) |
| Licencia | No disponible |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El artefacto es un adaptador LoRA empaquetado con la libreria `peft`, pensado para cargarse sobre un modelo base de la familia Llama y sobre Mi:dm (modelo coreano de KT). La model card no detalla rango del adaptador, modulos objetivo, hiperparametros de entrenamiento ni composicion del dataset; solo indica la etiqueta `design-strategy` como eje tematico. No se documenta el numero de tokens de entrenamiento ni si hubo RLHF o DPO.

La innovacion declarada de la version v2 no es arquitectonica sino metodologica: se mantienen los pesos y se incorpora una evaluacion de preferencia humana interna sobre 11 tipos de tarea de diseno, 22 preguntas y 143 juicios, con respuestas generadas a 1.024 tokens. El resultado es un 53,2 % de preferencia del modelo ajustado (75 de 141 juicios validos, excluyendo 2 casos de dificultad de juicio), un 59,5 % si se excluyen los empates (75 de 126) y ventaja relativa en 14 de 22 preguntas. El propio autor advierte que estas cifras no son medidas de precision, productividad ni validacion externa independiente.

## Capacidades

- Generacion de texto en coreano orientada a consultoria de diseno y estrategia de negocio.
- Descomposicion de problemas: separa problema superficial y causa raiz en situaciones de producto y UX.
- Formulacion de alternativas estrategicas con criterios de priorizacion y recomendacion explicita.
- Planes de ejecucion con pasos, responsables, criterios de aceptacion y gestion de riesgos.
- Soporte de flujos con datos inyectados por RAG: la model card muestra ejemplos donde el contexto del cliente y el pain point se pasan en el prompt.
- Adaptacion a perfiles de proyecto (rol, industria, tamano de equipo, madurez de la empresa, presupuesto y plazo).
- Capacidades multilingues: solo coreano declarado; en los ejemplos el modelo base responde en ingles y el ajustado en coreano.
- No se documenta soporte de tool calling, function calling, agentes multi-paso, vision, audio ni modo de razonamiento explicito con etiquetas think.

## Casos de uso

- Definicion de estrategia UX en comercio electronico: se inyecta el perfil del usuario, la etapa del journey y el pain point (por ejemplo, aislamiento algoritmico en recomendaciones) y el modelo devuelve el problema nuclear, alternativas y acciones concretas sobre la pantalla de recomendaciones.
- Evaluacion de servicios de realidad aumentada en retail: con metricas de inicio de experiencia, conversion y motivos de devolucion, el modelo ayuda a decidir entre mejorar la precision del 3D o reforzar la informacion de compra, y propone criterios de calidad ligados a la conversion.
- Gestion de proyectos de packaging para exportacion: dado el contexto de una agencia de diseno regional, genera un orden de respuesta para reducir retrasos y retrabajos, con criterios de versionado, aprobadores y evidencias.
- Soporte a programas publicos de apoyo al diseno: estructura entregables por fase, planes de contingencia y criterios de revision para beneficiarios de programas institucionales.
- Branding y estrategia de marca para startups: contrasta alternativas segun objetivos de negocio, recursos y madurez organizativa, y prioriza las acciones por impacto y viabilidad.
- Revision de entregables en estudios de diseno: actua como revisor que cuestiona si un criterio mide lo relevante (por ejemplo, si la calidad visual de un prototipo se traduce en confianza de compra) y propone metricas alternativas.
- Formacion interna de equipos junior: genera preguntas guia y marcos de analisis para que perfiles con poca experiencia estructuren una propuesta de estrategia antes de la revision senior.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El unico dato de evaluacion es el A/B de preferencia interna que se resume a continuacion:

| Metrica | Resultado | Base de calculo |
|---|---:|---|
| Preferencia del modelo ajustado (principal) | 53,2 % | 75/141, empates incluidos y dificultad de juicio excluida |
| Preferencia del modelo ajustado (secundaria) | 59,5 % | 75/126, solo juicios con ganador elegido |
| Preguntas con ventaja del ajustado | 14/22 | Numero de preguntas donde el ajustado supera al base |
| Recuento de juicios | Best 75, Base 51, empate 15, dificil 2 | 143 juicios totales |

No hay datos de MMLU, HumanEval, GSM8K ni de comparaciones con modelos de referencia.

## Requisitos de hardware

- El adaptador pesa 0,2 GB; el requisito real de VRAM lo determina el modelo base sobre el que se cargue, que no se especifica en la model card.
- Con un base de 7-8 mil millones de parametros en FP16 se necesitarian del orden de 16 GB de VRAM; en cuantizacion de 4 bits, alrededor de 6-8 GB, aunque estas cifras son estimaciones genericas y no estan confirmadas para este adaptador.
- GPU recomendadas: no disponible para este artefacto concreto; para el base tipico de la familia Llama serian razonables A100, H100 o RTX 4090, sin datos de rendimiento publicados.
- Despliegue: la carga habitual es `peft` + `transformers` sobre el modelo base; la compatibilidad con vLLM, TGI, llama.cpp u Ollama depende de que el base y el adaptador se fusionen o se sirvan con soporte LoRA, y no esta documentada.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Enfoque |
|---|---|---|---|---|---|
| IDINNOLAB-LLMS (iknowyou-LLM v2) | Adaptador LoRA | No disponible | No disponible | No disponible | Estrategia de diseno en coreano |
| Modelos base Llama (familia) | Modelo completo | Variable | Variable | Licencia Llama | Proposito general |
| Mi:dm (KT) | Modelo completo | No disponible | No disponible | No disponible | Modelo coreano de proposito general |
| Alternativas de consultoria vertical en coreano | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos publicos de benchmarks ni de una comparativa cuantitativa con alternativas de la misma categoria; la comparacion se limita a la naturaleza del artefacto y al modelo base empleado.

## Limitaciones y advertencias

- El A/B de preferencia es interno, con 143 juicios y sin validacion externa independiente; no mide exactitud ni productividad y no debe extrapolarse a otros dominios ni a otros modelos base.
- La model card advierte explicitamente que las cifras no son aplicables como preferencia de Llama.
- Solo se declara coreano; el uso en castellano no esta soportado ni evaluado.
- No se especifica el modelo base exacto, lo que impide reproducir el entorno de evaluacion y complica el despliegue.
- No hay licencia declarada: el uso comercial queda en situacion juridica indeterminada hasta que el autor la concrete.
- Riesgo de alucinacion en datos normativos y regulatorios: en el ejemplo de packaging de exportacion el propio autor indica que las normas de etiquetado del pais de destino deben verificarse por separado.
- Sesgo de dominio: el ajuste esta orientado a estrategia de diseno y programas de apoyo; el rendimiento en tareas generales puede degradarse respecto al base.
- Artefacto de muy baja adopcion (0 descargas, 2 likes) y sin pipeline declarado en Hugging Face; no hay garantias de mantenimiento.
- No se documentan limitaciones de contexto mas alla de la ventana del modelo base, que se desconoce.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/pibuchi/IDINNOLAB-LLMS
- Notas de version v2 (referenciadas en la model card): RELEASE_NOTES.md
- Metodologia de evaluacion humana (referenciada en la model card): HUMAN_EVALUATION.md
- No se han encontrado en la busqueda web papers, blogs, repositorios ni demos adicionales.
