# Theosphil/rl-last-mile

## Resumen

RL-Last-Mile es un repositorio de checkpoints entrenados y artefactos de evaluación para el despacho de flotas en reparto de última milla (last-mile delivery), desarrollado por el usuario Theosphil. No se trata de un modelo de lenguaje, sino de un conjunto de políticas de aprendizaje por refuerzo (PPO, actor-critic y redes de valor espaciotemporales) que resuelven el problema de asignación de pedidos a conductores en entornos urbanos, combinando en algunos casos el aprendizaje por refuerzo con el algoritmo húngaro para la asignación óptima.

El repositorio incluye dos fases claramente diferenciadas: una primera etapa sobre una ciudad sintética de 10x10 km (etapas 1 a 5) y una segunda etapa (etapa 6) entrenada y evaluada sobre datos reales del dataset Cainiao-AI/LaDe, región de Jilin (región 109). En esta última, el checkpoint híbrido (RL de valor espacial más algoritmo húngaro) reporta 1.087,25 dólares por día con 117,1 pedidos, un SLA del 99,4 % y una distancia media de recogida de 1,02 km, posicionándose como el mejor de los seis despachadores comparados según la model card.

Su relevancia actual radica en que aborda un problema de investigación operativa con impacto directo en logística: la asignación dinámica de flotas bajo restricciones de tiempo (SLA). El repositorio es pequeño (0,0 GB de tamaño reportado) y se publica bajo licencia MIT, lo que facilita su reproducción y uso comercial, aunque la información técnica sobre arquitectura interna y datos de entrenamiento es limitada.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Aprendizaje por refuerzo: PPO actor-critic con puntuación de candidatos multi-conductor; red de valor espaciotemporal semi-MDP (híbrido RL + algoritmo húngaro) |
| Parámetros totales | no disponible |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (no es un modelo de lenguaje) |
| Tipos de cuantización | no disponible (checkpoints en PyTorch `.pt`) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | PyTorch (`.pt`): `ppo_dispatch.pt`, `hybrid_spatial_value.pt`, `lade_ppo.pt`, `lade_hybrid.pt` |

## Arquitectura y entrenamiento

El repositorio contiene cuatro checkpoints principales. En la ciudad sintética, `ppo_dispatch.pt` implementa un PPO actor-critic con puntuación de candidatos multi-conductor, y `hybrid_spatial_value.pt` implementa una red de valor espaciotemporal semi-MDP V_φ(x, y, t) combinada con asignación. En la fase de datos reales, `lade_ppo.pt` es un PPO multi-conductor entrenado sobre turnos reales de Jilin, y `lade_hybrid.pt` combina el valor espacial RL con el algoritmo húngaro para la asignación de pedidos a conductores.

El entrenamiento de la etapa 6 se realizó estrictamente sobre 125 días naturales anteriores (del 0513 al 0919) y se evaluó sobre 42 días futuros no vistos (del 0920 al 1031), lo que constituye una validación temporal fuera de muestra. El dataset utilizado es Cainiao-AI/LaDe, un conjunto de referencia para investigación en reparto de última milla. No se especifican en la información disponible el número de tokens, la composición detallada del dataset ni si se aplicaron técnicas de RLHF o DPO (no aplicables a este tipo de modelo).

## Capacidades

- Despacho de flotas multi-conductor: asignación de pedidos a conductores mediante puntuación de candidatos con PPO.
- Optimización de asignación con el algoritmo húngaro combinada con valor espacial aprendido.
- Estimación de valor espaciotemporal V_φ(x, y, t) para decisiones de asignación dependientes de la posición y el tiempo.
- Cumplimiento de acuerdos de nivel de servicio (SLA): los checkpoints reportan tasas de SLA del 88,9 % al 99,5 %.
- Minimización de distancia de recogida: el checkpoint híbrido de Jilin reporta 1,02 km de media.
- Replay interactivo de turnos: el repositorio incluye un explorador HTML5 Canvas autocontenido de cuatro pestañas (explorador de datos, replay animado lado a lado, deslizador de mapa de calor de valor espacial y curvas de entrenamiento con benchmark).
- No soporta tool calling, function calling, generación de texto, visión, audio ni razonamiento multi-paso en el sentido de los modelos de lenguaje; sus capacidades son exclusivamente de optimización de despacho.

## Casos de uso

- Despacho de reparto de última milla en producción: el checkpoint `lade_hybrid.pt` puede integrarse en un sistema de gestión de flotas para asignar pedidos a conductores en tiempo real, usando la red de valor espacial para priorizar asignaciones según posición y hora.
- Planificación de turnos y rutas en operadores logísticos: el modelo PPO multi-conductor permite simular y optimizar la asignación de pedidos a lo largo de un turno completo, con métricas de SLA y distancia de recogida.
- Evaluación de políticas de despacho antes de desplegar: el repositorio incluye logs paso a paso y `benchmark_summary.json` con 80 turnos, útiles para comparar políticas candidatas frente a líneas base.
- Investigación en investigación operativa: el replay de Jilin y el explorador interactivo permiten analizar visualmente el comportamiento de la política sobre datos reales y reproducir experimentos.
- Ajuste de compromisos de SLA: dado que los checkpoints reportan tasas de SLA entre el 88,9 % y el 99,5 %, un operador puede seleccionar la política que mejor equilibre coste por turno y cumplimiento de servicio.
- Análisis de demanda y mapas de calor: los gráficos de demanda y rutas (`city_demand_and_routes.png`) y el mapa de calor de valor espacial sirven para identificar zonas de alta demanda y ajustar la flota.
- Docencia y prototipado: al ser un repositorio pequeño con licencia MIT, es adecuado para cursos y prototipos de RL aplicado a logística sin coste de licencia.

## Benchmarks y rendimiento

Resultados reportados en la model card (sin verificación independiente):

| Política / checkpoint | Métrica principal | SLA | Distancia de recogida |
|---|---|---|---|
| `ppo_dispatch.pt` (ciudad sintética) | 13,61 por turno | 88,9 % | no disponible |
| `hybrid_spatial_value.pt` (ciudad sintética) | 62,93 por turno | 93,4 % | 3,08 km |
| `lade_ppo.pt` (Jilin real) | 35,55 por día | 99,5 % | no disponible |
| `lade_hybrid.pt` (Jilin real) | 1.087,25 $/día (117,1 pedidos) | 99,4 % | 1,02 km |

El checkpoint `lade_hybrid.pt` se reporta como el número 1 entre seis despachadores comparados en la evaluación de 42 días no vistos. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) porque no son aplicables a este tipo de modelo.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; al tratarse de redes neuronales pequeñas de despacho, es previsible que quepan en GPU de consumo, pero no se especifica.
- GPU recomendadas: no disponible en la información proporcionada.
- Compatibilidad con GPU de consumo: no confirmada; los checkpoints son archivos PyTorch `.pt` de tamaño reducido (repo de 0,0 GB), lo que sugiere que la inferencia es ligera.
- Opciones de despliegue: no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI (no aplicables); el despliegue sería mediante PyTorch y el código del repositorio GitHub `TomiwaPhilip/rl-last-mile`.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Datos de entrenamiento | SLA reportado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| RL-Last-Mile (`lade_hybrid.pt`) | RL + algoritmo húngaro | Cainiao-AI/LaDe, Jilin, 125 días | 99,4 % | MIT | Hugging Face |
| RL-Last-Mile (`lade_ppo.pt`) | PPO multi-conductor | Cainiao-AI/LaDe, Jilin, 125 días | 99,5 % | MIT | Hugging Face |
| RL-Last-Mile (`hybrid_spatial_value.pt`) | RL + valor espacial | Ciudad sintética 10x10 km | 93,4 % | MIT | Hugging Face |
| Otros despachadores del benchmark | no disponible | no disponible | no disponible | no disponible | no disponible |

La model card menciona que el checkpoint híbrido de Jilin queda primero entre seis despachadores, pero no detalla la identidad ni las métricas de los otros cinco. No se dispone de comparativas con modelos externos de investigación operativa en la información proporcionada.

## Limitaciones y advertencias

- La información técnica es escasa: no se detallan parámetros, arquitectura exacta de las redes, hiperparámetros de entrenamiento ni composición del dataset.
- El repositorio reporta 0 descargas y 0 likes, por lo que no hay evidencia de validación por parte de la comunidad.
- Los benchmarks son autoinformados por el autor y no han sido verificados de forma independiente.
- La evaluación se limita a la región de Jilin (región 109) del dataset LaDe; la generalización a otras ciudades o regiones no está demostrada.
- No hay información sobre sesgos, robustez ante distribución cambiante (concept drift) ni comportamiento en escenarios de demanda extrema.
- El SLA del 99,5 % de `lade_ppo.pt` y el 99,4 % de `lade_hybrid.pt` son muy próximos; la elección entre ambos debe basarse en métricas adicionales no publicadas.
- La licencia MIT permite uso comercial, pero el uso del dataset Cainiao-AI/LaDe puede estar sujeto a sus propias condiciones, no detalladas aquí.
- No es un modelo de lenguaje: no debe evaluarse con benchmarks de NLP ni usarse para generación de texto.

## Enlaces

- Hugging Face: https://huggingface.co/Theosphil/rl-last-mile
- Repositorio GitHub: https://github.com/TomiwaPhilip/rl-last-mile
- Dataset Cainiao-AI/LaDe: https://huggingface.co/datasets/Cainiao-AI/LaDe
- Explorador interactivo: `lade/explorer.html` (incluido en el repositorio)
- Bundle de datos: `lade/studio_bundle.json` (incluido en el repositorio)
