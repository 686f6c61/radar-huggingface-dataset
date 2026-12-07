# thurstonpowers/xll-spo-verifier

## Resumen

XLL SPO Verifier es un modelo de clasificación de texto especializado en la verificación de aserciones SPO (sujeto-predicado-objeto) de orientación actoral extraídas de estatutos y reglamentos de Estados Unidos. Lo desarrolla thurstonpowers como un fine-tune de tarea específica sobre Laya, un backbone ModernBERT-large de 421 millones de parámetros. Dado un fragmento fuente (una sección legal) y una aserción candidata, el modelo devuelve tres veredictos calibrados con probabilidad de verdadero/falso: dirección correcta de los roles semánticos, soporte completo de la afirmación y preservación del alcance de las restricciones.

El modelo forma parte de una cadena de extracción-verificación: se diseña para emparejarse con XLL SPO Nemotron 4B, que extrae las relaciones candidatas, mientras que este verificador las valida. La versión v1.1 introduce un contrato de tres preguntas que rompe con la revisión anterior de una sola pregunta (`claim_stated`), lo que lo hace relevante para pipelines de auditoría normativa y fact-checking legal automatizado.

Arquitectura transformer encoder (ModernBERT-large), 421,3 millones de parámetros totales, licencia Apache 2.0 y ejecución viable en CPU. El modelo está entrenado exclusivamente con fuentes federales estadounidenses (eCFR/GPO) y solo soporta inglés.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (ModernBERT-large, backbone de Laya) |
| Parametros totales | 421.293.830 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos safetensors; ejecutable en CPU) |
| Idiomas soportados | inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un fine-tune de parámetros completos sobre Laya, cuyo backbone es ModernBERT-large (arquitectura transformer encoder de 421 millones de parámetros). La tarea es de clasificación de texto: dada una sección fuente y una aserción candidata con su lectura resuelta (sujeto, predicado, objetivo, calificadores y participantes), el modelo realiza una única pasada hacia delante y emite tres veredictos con probabilidad calibrada (noul): `direction_correct`, `claim_supported` y `scope_preserved`. El contrato de preguntas está congelado en `questions.json`, con SHA-256 canónico y de fichero crudo documentados, y es byte-idéntico al usado en entrenamiento.

El entrenamiento se realizó sobre una flota DGX Spark con entrenamiento de parámetros completos y ritmo térmico (pausa a 87 °C, reanudación a 80 °C), micro-batch 1 y batch efectivo 64. Se completó 1 época de 2 planificadas (parada temprana del operador tras la primera época; después solo calibración y evaluación). El conjunto de entrenamiento tiene 61.279 filas (34.193 únicas) y 2.104 de desarrollo, con splits disjuntos por grupo de parte del CFR, deduplicación exacta de payload y rechazo de gold contradictorio. La calibración usó 4.767 ítems con grupos de fuente disjuntos. Los datos provienen de fuentes federales de EE. UU. (eCFR/GPO) generadas por profesor; Connecticut se usa aguas abajo, no en entrenamiento.

## Capacidades

- Verificación de aserciones SPO actorales: evalúa dirección de roles, soporte de la afirmación completa (roles, acción, modalidad, negación y significado del objetivo) y preservación de alcance (condiciones, excepciones, aplicabilidad, cantidades y alternativas AND/OR).
- Clasificación de texto con salida de probabilidad calibrada (noul) para tres preguntas en una sola pasada.
- Integración en cadena de extracción-verificación junto a XLL SPO Nemotron 4B.
- Ejecución en CPU, sin requisito de GPU.
- Soporte de bandas de decisión heurísticas (fallo si algún noul < 0,5; marca si < 0,65; en caso contrario, aprobado).
- Capacidades multilingües: no disponibles (solo inglés).
- Tool calling / function calling: no disponible.
- Razonamiento multi-paso o modo thinking: no disponible.
- Visión o audio: no disponible.

## Casos de uso

- Auditoría de cumplimiento normativo: el modelo verifica que las relaciones extraídas de estatutos y reglamentos reflejen fielmente el texto fuente, lo que permite construir colas de revisión para equipos legales que necesitan validar extracciones automáticas antes de publicarlas.
- Fact-checking legal automatizado: dada una afirmación sobre una sección del CFR, el verificador comprueba si la fuente soporta la relación completa, incluida modalidad y negación, lo que reduce falsos positivos en sistemas de consulta normativa.
- Control de calidad en pipelines de extracción de conocimiento: emparejado con XLL SPO Nemotron 4B, actúa como filtro de validación que descarta aserciones con dirección de roles incorrecta o alcance alterado antes de ingerirlas en una base de conocimiento.
- Generación de grafos de actores regulatorios: al verificar relaciones actor → relación → objetivo, permite construir grafos de obligaciones y permisos con evidencia citada y trazable.
- Revisión de contratos y políticas internas: aunque entrenado en fuentes federales, el contrato de tres preguntas puede aplicarse a textos normativos en inglés para detectar afirmaciones que omiten condiciones o excepciones.
- Detección de negaciones y modalidad mal capturadas: el veredicto `claim_supported` incluye negación y modalidad, lo que sirve para auditar resúmenes automáticos de normativa donde "podrá" se confunde con "deberá".
- Triaje en flujos de adjudicación: las bandas de decisión permiten enrutar automáticamente los casos claros y enviar a revisión humana solo los que caen por debajo de los umbrales.

## Benchmarks y rendimiento

Evaluación calibrada en held-out (`DEV_EVAL.json`, 6.312 ítems, grupos de fuente disjuntos):

| Metrica | Valor |
|---|---|
| Accuracy | 0,949 |
| Confianza media | 0,968 |
| ECE | 0,019 |
| Brier | 0,091 |
| Brier top-1 | 0,0455 |

Advertencia de calibración: la temperatura noul ajustada se saturó en el límite superior de su rango [0,5; 5], y el runtime de Laya reporta algunas entradas de temperatura del checkpoint fuera del intervalo válido (sustituidas por 0,5). Las confianzas deben tratarse como aproximadamente calibradas; la regla recomendada es el banding por umbrales, no la interpretación de confianza bruta. No se han publicado comparativas con otros modelos en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el modelo se ejecuta en CPU según la model card.
- GPU recomendadas: no aplica (ejecución en CPU documentada); no se especifican GPU.
- Cabe en GPU de consumo: no disponible (no se documenta requisito de GPU).
- Opciones de despliegue: runtime `laya` (librería `laya`, función `load`), con descarga vía `huggingface_hub` y fijado de revisión por commit para reproducibilidad.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| XLL SPO Verifier (este) | 421,3 M | no disponible | Verificación SPO legal (3 veredictos) | Apache 2.0 | Hugging Face |
| XLL SPO Nemotron 4B | 4 B (según nombre) | no disponible | Extracción de relaciones SPO | no disponible | Hugging Face (thurstonpowers) |
| Laya (base) | 421 M (ModernBERT-large) | no disponible | Modelo base generalista | no disponible | Hugging Face (convaiinnovations) |

No se dispone de datos de rendimiento comparativo entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- Solo verifica afirmaciones enviadas; no detecta relaciones que nunca se sometieron (soporte de aserción no equivale a completitud de la sección).
- Entrenado con fuentes federales de EE. UU. (datos profesor eCFR/GPO); Connecticut se usa aguas abajo, no en entrenamiento, por lo que la generalización a otras jurisdicciones no está validada.
- Los veredictos de alcance y roles son juicios del modelo sobre evidencia citada; los flujos de adjudicación deben tratar marcas y fallos como colas de revisión, no como verdad de referencia.
- Calibración imperfecta: temperatura saturada y entradas fuera de rango sustituidas; no interpretar confianzas brutas como probabilidades exactas.
- Solo inglés; no hay soporte multilingüe documentado.
- Riesgo de alucinación: no disponible en la información (el modelo es clasificador, no generativo).
- Sesgos conocidos: no disponibles.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero la proveniencia de los pesos y el binding del conjunto de preguntas deben respetarse para reproducibilidad.
- La v1.1 es un cambio incompatible con la revisión anterior (`claim_stated`); campañas que citan `thurstonpowers/xll-laya-verifier (checkpoint laya-2ep)` deben recuperar esa revisión por historial git.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/thurstonpowers/xll-spo-verifier
- Dataset de replicación: https://huggingface.co/datasets/thurstonpowers/xll-spo-verifier
- Modelo de extracción emparejado: https://huggingface.co/thurstonpowers/xll-spo-nemotron-4b
- Modelo base Laya: https://huggingface.co/convaiinnovations/laya
