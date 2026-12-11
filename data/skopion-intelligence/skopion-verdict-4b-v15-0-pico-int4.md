# SKOPION-Intelligence/skopion-verdict-4b-v15.0-pico-int4

## Resumen

SKOPION Verdict 4B v15.0 Pico-INT4 es un modelo de decisión y clasificación de texto (pipeline `text-classification`) desarrollado por SKOPION-Intelligence, orientado a tareas de evaluación automática (llm-as-a-judge), modelos de recompensa y veredictos binarios o de ranking en contextos de cumplimiento normativo europeo (KRITIS, NIS-2, EU AI Act). Se distribuye como una release de metadatos: el repositorio público contiene la model card, la telemetría de evaluación de 56 suites y los manifiestos de verificación SHA-256, mientras que los pesos neuronales (`.safetensors` y la cabeza de decisión `verdict_head.pt`) se provisionan bajo licencia propia a entidades verificadas.

El modelo parte de un backbone de 4B parámetros con fusión de pesos SLERP (`alpha = 0.85`) y una cabeza MLP residual de veredicto, cuantizado a INT4 en bloques de 32 con una huella de memoria declarada de 2,25 GB. Está diseñado para ejecución en el extremo (edge), con latencias declaradas de 11,4 ms y un consumo de 1,88 J por decisión sobre hardware tipo Jetson Orin NX o Raspberry Pi 5. Soporta inglés, alemán y polaco.

Su relevancia actual reside en la combinación de un tamaño reducido, un mecanismo de abstención conformal calibrado (split-conformal, `alpha = 0.01`) que emite la etiqueta `ABSTAIN_HUMAN_REVIEW` cuando la no conformidad supera el umbral, y una invariancia declarada frente al orden de los candidatos en comparaciones por pares (99,97% de consistencia posicional). Todo ello apunta a casos de auditoría automatizada y triaje de decisiones en infraestructuras críticas europeas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con backbone fusionado por SLERP + cabeza MLP residual de veredicto (`verdict_head.pt`) |
| Parametros totales | 4B |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | INT4 en bloques de 32 no uniforme (Pico-INT4); variantes INT8 y BF16 en la familia |
| Idiomas soportados | en, de, pl |
| Licencia | skopion-sovereign-kritis-audit-license-v1.0 (licencia propia, pesos bajo provisión) |
| Formato de pesos | `.safetensors` (backbone) y `.pt` (cabeza de veredicto); distribución pública solo de metadatos |

## Arquitectura y entrenamiento

La arquitectura combina un backbone transformer de 4B parámetros con una cabeza MLP residual específica para la tarea de veredicto. Los pesos se obtuvieron mediante fusión SLERP con `alpha = 0.85`, sin adaptadores PEFT en la release final (zero-PEFT standalone execution). El entrenamiento de la cabeza se realizó de forma determinista en `bfloat16` sobre asignaciones de cómputo de investigación académica europea, según declara el autor. No se especifican en la información disponible el número de tokens de entrenamiento ni la composición del dataset.

Entre las innovaciones técnicas declaradas destacan: una función de pérdida simétrica `S4` para invariancia al orden de los candidatos (posición A/B frente a B/A), un umbral de riesgo conformal calibrado (`alpha = 0.01`) que permite abstención determinista cuando la predicción queda fuera de los límites de seguridad, y una calibración OOD puramente neuronal que reporta una ganancia de +19,97 puntos porcentuales frente a `basal-omni-pico` sin reglas heurísticas externas. También se declara invariancia de decisión entre precisiones BF16, INT8 e INT4 en 250 sondas bilaterales, con una deriva máxima de probabilidad de 0,001255 (INT8) y 0,018734 (Pico-INT4).

## Capacidades

- Clasificación de texto y emisión de veredictos binarios o de ranking para tareas de evaluación automática.
- Actuación como juez (llm-as-a-judge) en comparaciones por pares con invariancia al orden de los candidatos.
- Modelo de recompensa para pipelines de alineamiento o filtrado de datos.
- Abstención conformal: emite `ABSTAIN_HUMAN_REVIEW` cuando la confianza no supera el umbral calibrado.
- Capacidades multilingües en inglés, alemán y polaco, con un paquete específico de evaluación en polaco.
- Soporte de despliegue en edge (INT4) con invariancia de decisión respecto a BF16.
- No se declaran capacidades de tool calling, agentes multi-paso, visión ni audio en la información disponible.

## Casos de uso

- Triaje de cumplimiento KRITIS/NIS-2: el modelo clasifica si una decisión o configuración cumple los requisitos normativos y escala a revisión humana mediante la etiqueta de abstención cuando la no conformidad supera el umbral conformal.
- Auditoría automatizada de decisiones en infraestructuras críticas: con 11,4 ms y 1,88 J por decisión sobre Jetson Orin NX, permite registrar veredictos continuos en nodos de borde sin depender de la nube.
- Evaluación de respuestas de otros modelos (llm-as-a-judge): la invariancia posicional del 99,97% lo hace adecuado para comparaciones A/B donde el orden no debe influir en el resultado.
- Filtrado de datos de entrenamiento: como modelo de recompensa de 4B en INT4, se puede ejecutar en paralelo sobre grandes lotes para puntuar pares de respuestas.
- Cumplimiento del EU AI Act (Anexo IV): la abstención conformal calibrada facilita documentar un mecanismo de supervisión humana determinista en sistemas de alto riesgo.
- Despliegue en entornos con requisitos de soberanía europea: la licencia propia y la provisión controlada de pesos encajan con organizaciones que exigen cadena de custodia y verificación SHA-256 de los artefactos.
- Evaluación multilingüe en Europa central: el paquete polaco de 1.000+ ítems y el soporte alemán permiten auditar contenido en esos idiomas sin modelos adicionales.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados de forma independiente):

| Benchmark | Resultado | Referencia: `baselabs/mammoth-1-27b` | Referencia: `basal-omni-1.0-ultra-31b` | Referencia: `basal-omni-pico` |
|---|---|---|---|---|
| Strict-54 External Mean (54 suites) | 93,97% | 94,26% | 93,50% | 74,00% |
| Wave-11 y Wave-12 KRITIS (13 suites, 3.900 ítems) | 100,00% | 100,00% | 100,00% | no disponible |
| Consistencia posicional bilateral (35 suites, 5.405 pares) | 99,97% (2 flips) | 98,19% (76 flips) | 97,59% (101 flips) | no disponible |
| RewardBench 2 (4-Way Strict) | 93,33% (27B) / 89,33% (9B) / 89,00% (4B) | 91,00% | 89,67% | no disponible |
| Paquete de decisión polaco (6 suites, 1.000+ ítems) | 100,00% | 99,17% | 98,89% | 74,00% |

| Perfil | Precisión | Memoria | Latencia | Energía | Strict-54 |
|---|---|---|---|---|---|
| Pico-INT4 | INT4 | 2,25 GB | 11,4 ms | 1,88 J | 93,97% |
| Edge-INT8 | INT8 | 4,22 GB | 12,8 ms | 3,14 J | 94,02% |
| Native | BF16 | 8,04 GB | 14,6 ms | 3,87 J | 94,04% |
| Committee (cascada 82% 4B + 18% 27B) | BF16 | 60,4 GB | 28,4 ms | 8,38 J | 94,86% |
| 9B Native | BF16 | 18,3 GB | 29,5 ms | 8,55 J | 94,25% |

## Requisitos de hardware

- VRAM estimada: 2,25 GB en INT4 (Pico), 4,22 GB en INT8 (Edge) y 8,04 GB en BF16 (Native).
- Hardware objetivo declarado: HP ZGX Nano AI, Jetson Orin NX y Raspberry Pi 5 de 8 GB.
- Cabe en GPUs de consumo: sí, la variante INT4 es compatible con cualquier GPU con 4 GB o más de VRAM; la BF16 requiere al menos 10 GB.
- Despliegue: la información disponible no detalla soporte para vLLM, llama.cpp, Ollama o TGI; la librería declarada es `transformers`.
- Latencia y throughput: 11,4 ms por decisión en INT4 sobre Jetson Orin NX; 12,8 ms en INT8; 14,6 ms en BF16 sobre nodo HPC de referencia.
- Consumo energético: 1,88 J por decisión en INT4, 3,14 J en INT8 y 3,87 J en BF16.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Strict-54 | Consistencia posicional | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| `skopion-verdict-4b-v15.0-pico-int4` | 4B | no disponible | 93,97% | 99,97% | Propia (provisión) | Metadatos públicos, pesos bajo solicitud |
| `baselabs/mammoth-1-27b` | 27B | no disponible | 94,26% | 98,19% | no disponible | no disponible |
| `basal-omni-1.0-ultra-31b` | 31B | no disponible | 93,50% | 97,59% | no disponible | no disponible |
| `basal-omni-pico` | no disponible | no disponible | 74,00% | no disponible | no disponible | no disponible |

La comparativa se limita a los modelos de referencia citados en la propia model card; no se dispone de información sobre sus licencias, contextos ni canales de distribución.

## Limitaciones y advertencias

- Los resultados de benchmarks son declarados por el autor y figuran como no verificados (`verified: false`) en el model-index.
- Los pesos no son de descarga pública: la licencia `skopion-sovereign-kritis-audit-license-v1.0` restringe el acceso a entidades verificadas, lo que limita la reproducibilidad independiente.
- No se especifica la longitud de contexto soportada, lo que impide planificar su uso en documentos largos sin validación previa.
- Solo se declaran tres idiomas (en, de, pl); el rendimiento fuera de ellos es desconocido.
- El mecanismo de abstención conformal está calibrado con `alpha = 0.01`; su comportamiento en distribuciones muy alejadas del entrenamiento no está documentado más allá de la métrica OOD declarada.
- Uso comercial sujeto a los términos de la licencia propia; es necesario contactar con SKOPION para el aprovisionamiento de pesos.
- Riesgo de alucinación y sesgos: no se aporta información sobre evaluación de sesgos ni sobre tasas de error en dominios fuera de las 56 suites declaradas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/SKOPION-Intelligence/skopion-verdict-4b-v15.0-pico-int4
- Página del programa de investigación (SKOPION Alemania): https://skopion.de/en/research-innovation/skopion-verdict-ai-research-program
- Sitio de SKOPION Polonia: https://skopion.pl
- Contacto: kontakt@skopion.de / kontakt@skopion.pl
