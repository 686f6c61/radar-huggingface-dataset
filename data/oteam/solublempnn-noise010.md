# oteam/solublempnn-noise010

## Resumen

`oteam/solublempnn-noise010` es una implementación no oficial de ProteinMPNN, el modelo de diseño de secuencias de proteínas con backbone fijo publicado por Dauparas et al. en *Science* (2022). Lo mantiene el equipo OFoldX (OTeam-AI4S) dentro de la librería `ofoldx` y se distribuye en Hugging Face con licencia AGPL-3.0. La variante concreta corresponde al modelo "soluble" (orientado a proteínas solubles) entrenado con ruido coordenado de 0,10 Å, una de las diez variantes de la familia publicadas por el mismo equipo.

El modelo resuelve el problema de *inverse folding*: dada una estructura de proteína (coordenadas del backbone), genera secuencias de aminoácidos compatibles con ese esqueleto. Es relevante para pipelines de diseño computacional de proteínas porque reduce el coste de búsqueda en el espacio de secuencias, permitiendo fijar residuos, restringir identidades y aplicar perfiles de secuencia. Con 1.673.592 parámetros y bloques de message passing sobre un grafo de vecinos espaciales (48 vecinos, hidden size 128, 3 bloques de encoder y 3 de decoder), es un modelo muy ligero que se ejecuta en CPU o en cualquier GPU de consumo.

No es un modelo de lenguaje: no genera texto, no soporta tool calling ni tiene ventana de contexto en el sentido habitual. Su "longitud de contexto" es el número de residuos del backbone de entrada, que en la práctica queda limitado por el coste del grafo de vecinos y la memoria disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal de message passing autorregresiva sobre grafo espacial de residuos (ProteinMPNN) |
| Parametros totales | 1.673.592 (1,674 M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (depende del numero de residuos del backbone de entrada) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (modelo de biologia estructural, no linguistico) |
| Licencia | AGPL-3.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

ProteinMPNN representa cada residuo como un nodo de un grafo de vecinos espaciales (48 vecinos por defecto) y codifica la geometría del backbone con bloques de message passing. El encoder tiene 3 bloques y el decoder otros 3, con un tamaño oculto de 128. La decodificación es autorregresiva en un orden causal muestreado, lo que permite condicionar la generación a posiciones fijas, identidades ligadas, restricciones por posición y perfiles de secuencia. El modelo "soluble" usa los átomos N, CA, C y O del backbone completo, a diferencia de la variante CA-only (1,642 M parámetros).

La variante `noise010` se entrenó con ruido coordenado de 0,10 Å aplicado a las coordenadas de entrenamiento, lo que la hace más robusta frente a desviaciones geométricas del backbone de entrada. El modelo card no detalla el número de tokens, la composición del dataset ni si hubo RLHF o DPO; únicamente remite a la sección de Training Details del card original. La familia incluye variantes con ruido de 0,02, 0,10, 0,20 y 0,30 Å tanto para backbone completo como para soluble y CA-only. No hay innovaciones adicionales documentadas más allá del propio esquema de message passing y del muestreo de orden causal.

## Capacidades

- Diseño de secuencias de proteínas condicionado a un backbone fijo (inverse folding).
- Puntuación de secuencias: cálculo de log-verosimilitudes negativas por residuo y globales sobre una estructura dada.
- Generación autorregresiva con orden causal muestreado (parámetro `num_decoding_orders`).
- Restricciones de diseño: posiciones fijas, identidades ligadas entre residuos, restricciones de aminoácidos por posición y perfiles de secuencia.
- Muestreo de múltiples candidatos por estructura con control de semilla.
- Robustez a ruido geométrico de 0,10 Å en las coordenadas de entrada.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso, visión, audio ni capacidades multilingües.

## Casos de uso

- Rediseño de secuencias sobre estructuras experimentales: dado un backbone resuelto por cristalografía o crio-EM, el modelo propone secuencias alternativas compatibles con la geometría observada, útil para estudiar determinantes de plegamiento y estabilidad.
- Diseño de proteínas solubles: la variante "soluble" está orientada a esqueletos de proteínas destinadas a expresión en disolución, por lo que encaja en campañas de diseño de enzimas o anticuerpos con requisitos de solubilidad.
- Fijación de motivos funcionales: las restricciones por posición permiten conservar residuos catalíticos o de unión mientras se rediseña el resto del esqueleto, algo habitual en ingeniería de enzimas.
- Puntuación de secuencias candidatas: el pipeline `score` devuelve log-verosimilitudes negativas que sirven para priorizar variantes generadas por otros métodos o para filtrar diseños antes de síntesis.
- Integración en pipelines de diseño generativo: el modelo se puede encadenar con generadores de backbone (diffusion, hallucination) para producir secuencias a partir de esqueletos sintéticos, con la ventaja de su bajo coste computacional.
- Análisis de tolerancia mutacional: comparando puntuaciones entre secuencia nativa y mutantes se obtiene una señal de compatibilidad estructural que puede guiar experimentos de mutagénesis.
- Uso en entornos con recursos limitados: con 1,674 M parámetros y 0,168 GFLOPs por forward (0,084 GMACs en la entrada sintética de ejemplo), se puede ejecutar en CPU o en GPU de gama baja para cribados masivos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El model card no incluye métricas comparativas (por ejemplo, perplejidad, tasa de recuperación de secuencia nativa o valores de pLDDT tras plegado) para esta variante concreta.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en precisión completa (1,674 M parámetros en fp32 ocupan aproximadamente 6,7 MB de pesos); el cuello de botella real es el grafo de vecinos y el número de residuos de la estructura de entrada, no el modelo.
- GPU recomendadas: cualquier GPU con al menos 1-2 GB de VRAM; funciona sin problemas en RTX 3060, RTX 4090, A100 o H100, aunque no necesita ninguna de las de gama alta.
- Cabe en GPU de consumo y también en CPU; para estructuras grandes conviene GPU para reducir el tiempo de construcción del grafo y del forward.
- Opciones de despliegue: la librería `ofoldx` (dependencia obligatoria, instalable con `pip install ofoldx`) expone los pipelines `design` y `score`. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput estimados: no disponibles. Los FLOPs y MACs publicados (0,168 G y 0,084 G) corresponden a un único forward sobre la entrada sintética pequeña del ejemplo de la API, no a una estructura real.

## Comparativa con modelos similares

| Modelo | Parametros | Backbone | Ruido de entrenamiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| oteam/solublempnn-noise010 | 1,674 M | N, CA, C, O | 0,10 Å | AGPL-3.0 | Hugging Face (ofoldx) |
| oteam/solublempnn | 1,674 M | N, CA, C, O | Sin ruido | AGPL-3.0 | Hugging Face (ofoldx) |
| oteam/proteinmpnn-noise010 | 1,674 M | N, CA, C, O | 0,10 Å | AGPL-3.0 | Hugging Face (ofoldx) |
| oteam/proteinmpnn-ca-only-noise010 | 1,642 M | Solo CA | 0,10 Å | AGPL-3.0 | Hugging Face (ofoldx) |
| ProteinMPNN oficial (dauparas/ProteinMPNN) | 1,674 M (arquitectura estándar) | N, CA, C, O | No disponible en la información | MIT (según repositorio original; no confirmado en la información) | GitHub |

No se dispone de datos de rendimiento comparativo entre variantes en la información proporcionada.

## Limitaciones y advertencias

- Implementación no oficial: el equipo que publicó ProteinMPNN no escribió este model card; el modelo lo ha reempaquetado el equipo OFoldX. Conviene validar los resultados frente al repositorio oficial antes de usarlo en producción.
- Licencia AGPL-3.0: es copyleft fuerte. El uso comercial en servicios de red puede obligar a liberar el código derivado; revisar implicaciones legales antes de integrarlo en productos propietarios.
- Dependencia de `ofoldx`: los pesos requieren esta librería para cargarse; no hay formato GGUF ni safetensors estándar listo para otros frameworks.
- Riesgo de sobreajuste al backbone de entrada: el modelo asume una geometría de backbone plausible; esqueletos mal construidos o con huecos producen secuencias poco fiables.
- No es un modelo de lenguaje: no tiene capacidades de texto, razonamiento, código ni multilingües; no debe evaluarse con benchmarks de LLM.
- Sesgos: no hay información sobre sesgos en la información disponible; el modelo aprende de la distribución de estructuras del PDB, con el sesgo de composición que ello implica.
- Sin métricas publicadas: no hay benchmarks ni evaluaciones independientes para esta variante concreta, lo que dificulta comparar su calidad frente a las otras nueve variantes de la familia.
- Número de descargas muy bajo (31) y ningún "like" en el momento de la consulta; el ecosistema de usuarios es reducido, lo que implica menos validación comunitaria.
- El tamaño del repositorio aparece como 0.0 GB en los metadatos del Hub, lo que puede indicar problemas de empaquetado o de cálculo del tamaño; verificar la descarga antes de usarlo en producción.

## Enlaces

- Hugging Face: https://huggingface.co/oteam/solublempnn-noise010
- Paper: https://doi.org/10.1126/science.add2187
- Repositorio oficial de ProteinMPNN: https://github.com/dauparas/ProteinMPNN
- Código de la implementación en OFoldX: https://github.com/OTeam-AI4S/OFoldX/tree/main/ofoldx/models/proteinmpnn
- Librería ofoldx: https://ofoldx.valtech.ai/
- Variante soluble sin ruido: https://huggingface.co/oteam/solublempnn
- Variante soluble con ruido 0,02 Å: https://huggingface.co/oteam/solublempnn-noise002
- Variante soluble con ruido 0,20 Å: https://huggingface.co/oteam/solublempnn-noise020
- Variante soluble con ruido 0,30 Å: https://huggingface.co/oteam/solublempnn-noise030
- Variante backbone completo: https://huggingface.co/oteam/proteinmpnn
- Variante CA-only con ruido 0,10 Å: https://huggingface.co/oteam/proteinmpnn-ca-only-noise010
