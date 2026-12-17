# track9/IRIS-Translate-1.0

## Resumen

IRIS-Translate 1.0 es un modelo de traduccion automatica neuronal (NMT) bidireccional persa-ingles desarrollado por el usuario track9 y publicado en Hugging Face bajo licencia Apache 2.0. Se distribuye en formato CTranslate2 con cuantizacion INT8 y ocupa aproximadamente 0,26 GB en disco (el repositorio completo pesa 0,5 GB), lo que lo situa en la categoria de modelos ligeros para despliegue en el borde (edge AI) y en CPU.

El modelo resuelve la traduccion en ambos sentidos (persa a ingles e ingles a persa) con un tamano de aproximadamente 0,28-0,29 mil millones de parametros, muy por debajo de los sistemas multilingues habituales como NLLB-200-3.3B o MADLAD-400-3B. El autor declara que supera a modelos entre 10 y 110 veces mas grandes en calidad media (chrF) sobre conjuntos de evaluacion generales, cientificos y de dominio tecnico, con latencias de milisegundos por frase en GPU T4 y de decenas a cientos de milisegundos en CPU de dos nucleos.

Su relevancia actual radica en la combinacion de un tamano muy reducido, licencia permisiva y rendimiento declarado competitivo frente a modelos de miles de millones de parametros, lo que lo hace adecuado para escenarios con restricciones de memoria o de coste computacional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de traduccion neuronal (NMT), distribuido en CTranslate2; detalles internos de capas no disponibles |
| Parametros totales | ~0,28-0,29 mil millones (0,29B en direccion FA->EN; 0,28B en EN->FA segun la model card) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | INT8 (formato principal distribuido); no se documentan otras cuantizaciones |
| Idiomas soportados | Ingles (en) y persa (fa), en ambos sentidos |
| Licencia | Apache 2.0 |
| Formato de pesos | CTranslate2 (INT8); tamano en disco ~0,26 GB por direccion, repositorio de 0,5 GB |

## Arquitectura y entrenamiento

El modelo es una arquitectura de traduccion automatica neuronal basada en Transformer, empaquetada para inferencia con CTranslate2 en precision INT8. La model card no detalla el numero de capas, dimensiones de atencion, cabezas ni la composicion exacta del dataset de entrenamiento; estos datos figuran como no disponibles en la informacion proporcionada.

Se describe como un sistema "unificado y autonomo" bidireccional persa-ingles, con dos direcciones (FA->EN y EN->FA) y dos perfiles de decodificacion: `Pro B4+Guard` (beam=4 con verificacion de 4 candidatos) orientado a maxima precision, y `Fast B1` (beam=1, decodificacion voraz) orientado a alto rendimiento. No se mencionan tecnicas de RLHF, DPO ni decodificacion especulativa en la informacion disponible. El autor afirma que el modelo esta optimizado para "maxima precision por parametro" y que se ha evaluado en dominios como noticias, literatura cientifica, contratos legales, documentacion tecnica y persa coloquial, aunque no se especifica el volumen de tokens de entrenamiento ni la procedencia de los datos.

## Capacidades

- Traduccion automatica bidireccional persa-ingles (FA->EN y EN->FA).
- Dos modos de decodificacion: `Pro B4+Guard` (beam=4, mayor calidad) y `Fast B1` (beam=1, mayor velocidad).
- Inferencia en GPU (verificada en Tesla T4) y en CPU de dos nucleos.
- Ejecucion en entornos con memoria muy limitada (~0,26 GB en INT8).
- Evaluado en dominios generales, cientificos, legales, tecnicos y de persa coloquial segun el autor.
- No se documentan capacidades de generacion de texto abierta, razonamiento, codigo, matematicas, vision, tool calling, agentes ni modo de razonamiento extendido; el modelo es especificamente de traduccion.

## Casos de uso

- Traduccion de documentacion tecnica persa a ingles en pipelines de integracion continua: el modelo cabe en 0,26 GB y puede ejecutarse en CPU de dos nucleos con latencias de ~136-186 ms por frase, lo que permite integrarlo en flujos de localizacion automatizados sin GPU dedicada.
- Atencion al cliente bilingue persa-ingles: el perfil `Fast B1` (1,41 ms/frase en T4) permite traducir conversaciones en tiempo real con baja latencia y coste minimo de infraestructura.
- Traduccion de articulos cientificos persas: el autor reporta 56,64 chrF en el conjunto ESPOSITO (n=400) de dominio cientifico, lo que lo hace adecuado para preprocesar literatura academica antes de analisis posteriores.
- Traduccion de contratos y textos legales: el perfil `Pro B4+Guard` con beam=4 y verificacion de candidatos esta orientado a textos donde la precision en negaciones y terminologia es critica.
- Despliegue en dispositivos de borde (edge AI): con cuantizacion INT8 y ~0,26 GB, el modelo puede ejecutarse en entornos sin GPU o con GPUs de gama baja, como aplicaciones de traduccion offline.
- Procesamiento por lotes de gran volumen: el modo `Fast B1` con 1,41 ms/frase en T4 permite traducir miles de frases por minuto en una sola GPU, adecuado para corpus masivos o backends de traduccion.
- Traduccion de contenido web y redes sociales con persa coloquial: el autor declara buen rendimiento en expresiones culturales e idiomaticas persas frente a modelos de mayor tamano.

## Benchmarks y rendimiento

Resultados declarados por el autor (metricas chrF con normalizacion `sacrebleu chrF`, word_order=0, no verificadas de forma independiente):

| Tarea | Conjunto de evaluacion | Metrica | Valor |
|---|---|---|---|
| FA -> EN | FLORES+ Devtest (pes_Arab -> eng_Latn) | chrF | 65,14 |
| FA -> EN | ESPOSITO Scientific Test (n=400) | chrF | 56,64 |
| FA -> EN | Hard-144 12-Domain Stress Suite | chrF | 61,39 |
| EN -> FA | FLORES+ Devtest (eng_Latn -> pes_Arab) | chrF | 57,61 |

Medias declaradas por el autor en la model card:

| Direccion | Perfil | Media chrF (3 suites) | Latencia T4 (batch) | Latencia CPU 2 nucleos |
|---|---|---|---|---|
| FA -> EN | Pro B4+Guard | 61,06 | 2,35 ms/frase | 186,2 ms/frase |
| FA -> EN | Fast B1 | 60,64 | 1,41 ms/frase | 136,4 ms/frase |
| EN -> FA | Pro B4+Guard | 50,97 | 2,46 ms/frase | 167,3 ms/frase |
| EN -> FA | Fast B1 | 50,89 | 1,52 ms/frase | 123,8 ms/frase |

Comparativa declarada por el autor en EN -> FA (media chrF de tres suites):

| Modelo | Parametros | Tamano | FLORES+ | ESPOSITO | Hard-144 | Media chrF |
|---|---|---|---|---|---|---|
| IRIS-Translate 1.0 EN->FA (Pro B4+Guard) | 0,28B | 0,25 GB | 57,61 | 47,47 | 47,83 | 50,97 |
| quickmt-en-fa | 0,2B | 0,4 GB | 56,16 | 46,73 | 44,71 | 49,20 |
| NLLB-200-3.3B EN->FA (INT8) | 3,34B | 3,38 GB | 53,67 | 44,95 | 43,58 | 47,40 |
| MADLAD-400-3B-MT EN->FA (INT8) | 3,0B | 2,98 GB | 49,53 | 42,68 | 40,29 | 44,17 |
| M2M100-1.2B EN->FA (INT8) | 1,24B | 4,97 GB | 45,85 | 36,20 | 32,30 | 38,12 |
| Qwen2.5-7B-Instruct EN->FA (Q4_K_M) | 7,6B | 4,68 GB | 36,80 | 36,21 | 28,68 | 33,90 |

El autor tambien declara que en FA -> EN el modelo supera a NLLB-3.3B (57,87 chrF medio), MADLAD-10B (56,71) y Qwen2.5-32B (58,1), con una ganancia media de +3,71 chrF sobre el mejor baseline en el conjunto adversarial de 12 dominios (Hard-144), ganando en 11 de 12 dominios. Estas cifras provienen exclusivamente de la model card y no han sido verificadas de forma independiente.

## Requisitos de hardware

- VRAM estimada: ~0,26 GB por direccion en INT8; el repositorio completo ocupa 0,5 GB. Cabe holgadamente en cualquier GPU consumer.
- GPU verificadas por el autor: Tesla T4 (15,6 GB) en Google Colab.
- GPU consumer: cabe en GPUs de gama baja y media (cualquier GPU con mas de 1 GB de VRAM); no se han publicado pruebas en RTX 4090, A100 o H100, pero por tamano son compatibles.
- CPU: verificado en CPU x86_64 de dos nucleos con 12,7 GB de RAM, con latencias de 123,8-186,2 ms por frase.
- Opciones de despliegue: CTranslate2 (formato nativo distribuido); no se documentan conversiones a GGUF, llama.cpp, Ollama, vLLM ni TGI.
- Throughput estimado: ~425-709 frases por segundo en T4 en modo batch segun las latencias declaradas (1,41-2,35 ms/frase).

## Comparativa con modelos similares

| Modelo | Parametros | Tamano en disco | Idiomas | Licencia | Calidad declarada (media chrF EN->FA) |
|---|---|---|---|---|---|
| IRIS-Translate 1.0 | 0,28-0,29B | 0,25-0,26 GB | en, fa | Apache 2.0 | 50,97 |
| quickmt-en-fa | 0,2B | 0,4 GB | en, fa | no disponible en la informacion | 49,20 |
| NLLB-200-3.3B (INT8) | 3,34B | 3,38 GB | multilingue (200 idiomas) | no disponible en la informacion | 47,40 |
| MADLAD-400-3B-MT (INT8) | 3,0B | 2,98 GB | multilingue | no disponible en la informacion | 44,17 |
| M2M100-1.2B (INT8) | 1,24B | 4,97 GB | multilingue | no disponible en la informacion | 38,12 |

La ventaja principal de IRIS-Translate 1.0 frente a los modelos multilingues es su tamano (mas de 10 veces menor que NLLB-200-3.3B) y su licencia Apache 2.0 explicita, con calidad declarada superior en el par persa-ingles. La contrapartida es que solo cubre dos idiomas, frente a los 200 de NLLB o los cientos de MADLAD.

## Limitaciones y advertencias

- Los benchmarks y comparativas proceden exclusivamente de la model card del autor y estan marcados como no verificados (`verified: false`); no hay evaluacion independiente disponible.
- Cobertura limitada a dos idiomas (persa e ingles); no es un modelo multilingue general.
- No se documenta la longitud maxima de contexto; las frases largas o documentos extensos pueden requerir segmentacion previa.
- Riesgo de alucinacion y errores en terminologia especializada no cuantificado; el autor reporta mejor rendimiento en negaciones y modismos persas, pero sin datos independientes.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- No se documentan datos de entrenamiento, composicion del corpus ni posibles sesgos derivados de ellos.
- Licencia Apache 2.0: permite uso comercial con atribucion, sin restricciones adicionales conocidas.
- El modelo tiene 0 descargas y 0 likes en Hugging Face en el momento de la consulta, por lo que no hay evidencia de uso en produccion por parte de la comunidad.
- No se documentan formatos alternativos (GGUF, safetensors) ni soporte en frameworks distintos de CTranslate2.
- El perfil `Pro B4+Guard` incluye verificacion de 4 candidatos, cuyo funcionamiento interno no se detalla en la informacion disponible.

## Enlaces

- Hugging Face: https://huggingface.co/track9/IRIS-Translate-1.0
- Dataset FLORES+ (referenciado en la model card): openlanguagedata/flores_plus
- Dataset ESPOSITO (referenciado en la model card): universitytehran/ESPOSITO
- CTranslate2 (libreria de inferencia): no se proporciona enlace en la informacion disponible
- No se han encontrado papers, blogs, repositorios ni demos adicionales en la informacion proporcionada.
