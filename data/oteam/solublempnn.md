# oteam/solublempnn

## Resumen

SolubleMPNN es una implementación no oficial de ProteinMPNN especializada en el diseño de secuencias para proteínas solubles. Se trata de una red neuronal de paso de mensajes (message-passing neural network) autorregresiva que, dada una estructura tridimensional de esqueleto proteico fija (átomos N, CA, C y O), genera secuencias de aminoácidos compatibles con esa geometría. El modelo lo publica el equipo OFoldX (OTeam-AI4S) dentro de su librería `ofoldx`, y deriva del trabajo original de Dauparas et al. publicado en *Science* en 2022.

El modelo es relevante en el contexto del diseño computacional de proteínas (*inverse folding*): permite, a partir de una estructura candidata generada por herramientas como AlphaFold o RFdiffusion, obtener secuencias que se plieguen de forma estable. La variante "soluble" está entrenada para favorecer perfiles de aminoácidos asociados a proteínas solubles, lo que resulta útil cuando se busca expresar la proteína diseñada en sistemas recombinantes sin formación de agregados.

Con 1,67 millones de parámetros, es un modelo muy compacto que cabe holgadamente en cualquier GPU, incluso en tarjetas de consumo. No es un modelo de lenguaje: no procesa texto ni mantiene conversaciones, sino grafos espaciales de residuos. Su licencia AGPL-3.0 impone obligaciones copyleft si se integra en servicios en red.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal de paso de mensajes autorregresiva sobre grafo de vecinos espaciales (encoder-decoder) |
| Parametros totales | 1.673.592 (1,674 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (depende del número de residuos de la estructura; vecinos k=48) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no aplica; modelo biológico) |
| Licencia | AGPL-3.0 |
| Formato de pesos | safetensors |
| Atomos de esqueleto | N, CA, C, O |
| Tamano oculto | 128 |
| Bloques encoder / decoder | 3 / 3 |
| Vecinos por residuo | 48 |
| Libreria | ofoldx |
| Pipeline | other (diseño/scoring de secuencias) |

## Arquitectura y entrenamiento

SolubleMPNN sigue la arquitectura de ProteinMPNN: cada residuo se representa como un nodo de un grafo de vecinos espaciales (k=48 vecinos por residuo), codificado mediante bloques de paso de mensajes con tamaño oculto de 128 y tres bloques de encoder y tres de decoder. La decodificación es autorregresiva en un orden causal muestreado, lo que permite condicionar el diseño a posiciones fijas, identidades ligadas, restricciones de aminoácido por posición y perfiles de secuencia.

La variante "soluble" se distingue de la versión estándar por el conjunto de entrenamiento: está orientada a proteínas solubles, de modo que el modelo aprende una distribución de aminoácidos sesgada hacia secuencias compatibles con expresión soluble. El autor no detalla en la model card el número exacto de tokens de entrenamiento, la composición del dataset ni si se aplicó RLHF o DPO (no aplica en este dominio); estos datos deben consultarse en el paper original. La model card sí ofrece variantes con ruido de coordenadas de entrenamiento (0,02, 0,10, 0,20 y 0,30 Å), lo que permite elegir el nivel de robustez frente a imprecisión estructural del esqueleto de entrada.

## Capacidades

- Diseño de secuencias de proteínas condicionado a un esqueleto fijo (*inverse folding*).
- Puntuación de secuencias: devuelve la log-verosimilitud negativa (NLL) global y por residuo en nats por residuo.
- Restricciones de diseño: posiciones fijas, identidades ligadas, restricciones de aminoácido específicas por posición y perfiles de secuencia.
- Muestreo de múltiples órdenes de decodificación (`num_decoding_orders`) para obtener estimaciones de scoring más robustas.
- Integración con un *packer* MPNN independiente para generar coordenadas de cadenas laterales tras el diseño.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües: es un modelo biológico especializado.
- No dispone de modo *thinking*, visión ni audio.

## Casos de uso

- Diseño de proteínas solubles de novo: dado un esqueleto generado por RFdiffusion o similar, SolubleMPNN propone secuencias con sesgo hacia solubilidad, adecuadas para expresión en *E. coli* o *Pichia*.
- Rediseño de superficies para mejorar solubilidad: se fijan las posiciones del núcleo hidrofóbico y se permite al modelo rediseñar la superficie, reduciendo la tendencia a agregación.
- Puntuación de candidatos en cribados computacionales: la NLL por residuo sirve como filtro para descartar secuencias poco plausibles antes de síntesis.
- *Epitope scaffolding* y vacunas: combinado con generadores de esqueleto, permite obtener secuencias para andamiajes que presenten epítopos concretos.
- Ingeniería de enzimas: rediseño de secuencias manteniendo el sitio activo fijo mediante restricciones por posición.
- *Pipeline* de diseño y empaquetado: junto al MPNN Packer del mismo repositorio, permite pasar de secuencia a estructura completa con cadenas laterales para validación posterior.
- Filtrado en bibliotecas de diseño: scoring masivo de miles de candidatos con múltiples órdenes de decodificación para priorizar los más verosímiles.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB con pesos en fp32 (1,67 M de parámetros); en la práctica, el cuello de botella es la estructura de entrada, no el modelo.
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM; funciona en CPU para estructuras pequeñas.
- Cabe en GPU de consumo: sí, en cualquier RTX (incluso series antiguas), GTX 1060 o superior, e integradas modernas.
- Opciones de despliegue: la librería `ofoldx` (pip install ofoldx) es la vía oficial; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles en la información proporcionada; dependen del número de residuos y del número de órdenes de decodificación solicitados.

## Comparativa con modelos similares

| Modelo | Parametros | Esqueleto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SolubleMPNN (este) | 1,674 M | N, CA, C, O | Soluble | AGPL-3.0 | Hugging Face (oteam) |
| ProteinMPNN (oteam) | 1,674 M | N, CA, C, O | General | AGPL-3.0 | Hugging Face (oteam) |
| ProteinMPNN original | ~1,7 M | N, CA, C, O | General | MIT (repo original) | GitHub dauparas |
| LigandMPNN | no disponible | N, CA, C, O + ligando | Con ligando | no disponible | GitHub dauparas |

La comparación con el ProteinMPNN original es la más directa: misma arquitectura y tamaño, pero distinto sesgo de entrenamiento (soluble frente a general). LigandMPNN amplía el condicionamiento a ligandos no proteicos, lo que lo hace adecuado para diseño en presencia de cofactores o sustratos.

## Limitaciones y advertencias

- Implementación no oficial: la model card advierte explícitamente que el equipo original de ProteinMPNN no la ha validado.
- Sesgo hacia solubilidad: al estar entrenado en proteínas solubles, puede producir secuencias subóptimas para proteínas de membrana o ambientes no acuosos.
- Dependencia del esqueleto de entrada: la calidad del diseño está acotada por la precisión del esqueleto; por ello existen variantes con ruido de coordenadas.
- Riesgo de secuencias no expresables: la NLL baja no garantiza expresión, plegamiento ni función; requiere validación experimental.
- Licencia AGPL-3.0: el uso en servicios en red obliga a liberar el código fuente derivado; revisar compatibilidad con uso comercial propietario.
- Idiomas y texto: no aplica; el modelo no procesa lenguaje natural.
- Sin benchmarks publicados en la información disponible: no se puede comparar cuantitativamente con alternativas sin consultar el paper original.
- Descargas muy bajas (11) y sin *likes*: ecosistema incipiente, menor soporte comunitario.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/oteam/solublempnn
- Variante estándar: https://huggingface.co/oteam/proteinmpnn
- Variantes con ruido: https://huggingface.co/oteam/proteinmpnn-noise002, https://huggingface.co/oteam/proteinmpnn-noise010, https://huggingface.co/oteam/proteinmpnn-noise020, https://huggingface.co/oteam/proteinmpnn-noise030
- Variantes solubles con ruido: https://huggingface.co/oteam/solublempnn-noise002, https://huggingface.co/oteam/solublempnn-noise010, https://huggingface.co/oteam/solublempnn-noise020, https://huggingface.co/oteam/solublempnn-noise030
- Variantes CA-only: https://huggingface.co/oteam/proteinmpnn-ca-only
- Ejemplo de entrenamiento: https://huggingface.co/oteam/proteinmpnn-training-example
- Paper original: https://doi.org/10.1126/science.add2187
- Repositorio oficial ProteinMPNN: https://github.com/dauparas/ProteinMPNN
- Código en OFoldX: https://github.com/OTeam-AI4S/OFoldX/tree/main/ofoldx/models/proteinmpnn
- Documentación de la librería: https://ofoldx.valtech.ai/
