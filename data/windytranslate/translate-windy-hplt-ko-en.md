# WindyTranslate/translate-windy-hplt-ko-en

## Resumen

`translate-windy-hplt-ko-en` es un modelo de traduccion automatica neuronica bilingue (coreano a ingles) desarrollado por Windstorm Labs y publicado bajo el perfil WindyTranslate en Hugging Face. Deriva del modelo Marian `HPLT/translate-ko-en-v2.0-hplt_opus` del proyecto HPLT, sobre el que se aplico un ajuste fino con LoRA y una posterior cuantizacion a INT8 en formato CTranslate2.

El modelo esta disenado para inferencia rapida en CPU, lo que lo hace adecuado para despliegues sin GPU en servicios de traduccion de bajo volumen o entornos con restricciones de recursos. Su tamano de repositorio es de aproximadamente 0,1 GB, coherente con un transformer Marian de escala reducida cuantizado a 8 bits.

Su relevancia radica en que ofrece una alternativa ligera y de licencia permisiva (CC-BY-4.0) para el par linguistico coreano-ingles, con artefactos verificados por hash SHA-256 y metricas publicadas sobre FLORES-200. No obstante, el ajuste fino se realizo con solo 2.000 pares de frases, por lo que las mejoras respecto al modelo base deben interpretarse con cautela.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Marian (transformer encoder-decoder) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | INT8 (CTranslate2) |
| Idiomas soportados | coreano (ko) a ingles (en), unico par |
| Licencia | CC-BY-4.0 |
| Formato de pesos | CTranslate2 (`model.bin`) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Marian, un transformer encoder-decoder orientado a traduccion automatica. El artefacto publicado esta en formato CTranslate2, una libreria de inferencia optimizada que permite ejecutar modelos Marian en CPU con cuantizacion INT8.

El proceso de construccion consistio en convertir la release Marian original de HPLT a CTranslate2, aplicar un ajuste fino con LoRA sobre datos paralelos y fusionar los adaptadores en los pesos base. Los hiperparametros documentados son: rango 8, alpha 16, tasa de aprendizaje 2,5e-06, 50 pasos, modulos objetivo `q_proj` y `v_proj`, semilla 42. El conjunto de entrenamiento fue `opus100_ko-en` con 2.000 pares de frases, y se modificaron 36 tensores. Tras la fusion se cuantizo a INT8. El autor publica los hashes SHA-256 del `model.bin` base y del artefacto final para trazabilidad.

## Capacidades

- Traduccion de texto coreano a ingles en un unico par linguistico.
- Inferencia en CPU gracias a la cuantizacion INT8 y al runtime CTranslate2.
- Decodificacion con busqueda por haz (beam search); en la evaluacion se uso beam 4.
- No soporta tool calling ni function calling.
- No dispone de modo de razonamiento ni capacidades de agente.
- No es multimodal: solo texto.
- No hay soporte multilingue mas alla del par ko-en.

## Casos de uso

- Traduccion de contenido editorial coreano a ingles en entornos sin GPU: el modelo puede ejecutarse en CPU con CTranslate2, lo que permite procesar articulos o notas de prensa en servidores modestos.
- Localizacion de documentacion tecnica: util para traducir manuales o fichas de producto del coreano al ingles en pipelines por lotes, aprovechando el bajo consumo de memoria.
- Preprocesado de datos para entrenamiento: traduccion masiva de corpus coreanos a ingles como paso previo a la construccion de datasets para otros modelos.
- Atencion al cliente en coreano con salida en ingles: integrado en un backend que reciba mensajes en coreano y genere respuestas o resumenes en ingles para equipos internacionales.
- Traduccion de resenas y comentarios de usuarios: procesamiento de feedback en coreano para analitica en ingles, con latencia baja en CPU.
- Prototipado y pruebas de concepto: validacion rapida de pipelines de traduccion sin necesidad de infraestructura GPU, gracias al tamano reducido del repositorio (0,1 GB).

## Benchmarks y rendimiento

Evaluacion publicada por el autor sobre FLORES-200 devtest (200 frases, beam 4, CTranslate2 INT8 en CPU):

| Metrica | Valor |
|---|---:|
| spBLEU | 28,25 |
| chrF | 54,19 |

No se han publicado resultados comparativos frente a otros modelos en la informacion disponible. No se realizo evaluacion humana.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica en el artefacto publicado, disenado para CPU; el repositorio ocupa aproximadamente 0,1 GB.
- GPU recomendadas: no disponible; el modelo esta optimizado para ejecucion en CPU con CTranslate2.
- Cabe en GPU consumer: si, dado su tamano reducido, aunque no es el escenario objetivo declarado.
- Opciones de despliegue: CTranslate2 (libreria nativa del artefacto); no se documentan conversiones a GGUF, Ollama, vLLM ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| translate-windy-hplt-ko-en | no disponible | no disponible | spBLEU 28,25 / chrF 54,19 en FLORES-200 | CC-BY-4.0 | Hugging Face (CTranslate2) |
| HPLT/translate-ko-en-v2.0-hplt_opus (base) | no disponible | no disponible | no disponible en la informacion | CC-BY-4.0 | Hugging Face |
| Otros modelos ko-en de Marian | no disponible | no disponible | no disponible | variable | Hugging Face |

La comparativa se limita al modelo base declarado, ya que no se dispone de datos de benchmarks de alternativas en la informacion proporcionada.

## Limitaciones y advertencias

- El ajuste fino se realizo con solo 2.000 pares de frases, por lo que la mejora sobre el modelo base puede ser limitada y poco generalizable.
- La evaluacion se hizo sobre FLORES-200, que es prosa periodistica y enciclopedica; el rendimiento en dominios especializados (legal, medico, tecnico) no esta validado.
- No se realizo evaluacion humana, por lo que la calidad percibida no esta contrastada.
- Unico par linguistico ko-en; no admite otros idiomas ni direccion inversa.
- Riesgo de alucinacion y de traducciones literales en frases ambiguas o con jerga, comun en modelos Marian de escala reducida.
- La licencia CC-BY-4.0 exige atribucion al proyecto HPLT y a Windstorm Labs; es compatible con uso comercial siempre que se mantenga la atribucion.
- El modelo es una modificacion de un modelo HPLT; cualquier redistribucion debe conservar la nota de atribucion.
- La cuantizacion INT8 puede introducir perdida de calidad respecto a los pesos en punto flotante originales.
- No se documentan sesgos especificos, pero al derivar de datos OPUS y HPLT puede heredar sesgos de esos corpus.

## Enlaces

- Hugging Face: https://huggingface.co/WindyTranslate/translate-windy-hplt-ko-en
- Modelo base: https://huggingface.co/HPLT/translate-ko-en-v2.0-hplt_opus
- Catalogo del autor: https://windytranslate.com/models/translate-windy-hplt-ko-en
- Aplicacion web del autor: https://windytraveler.com
