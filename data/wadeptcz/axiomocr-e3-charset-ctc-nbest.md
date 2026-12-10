# WadePTCZ/AxiomOCR-E3-charset-ctc-nbest

## Resumen

AxiomOCR-E3-charset-ctc-nbest es el componente E3 de la tuberia AxiomOCR, un sistema de OCR y extraccion de campos para documentos fiscales taiwaneses (facturas, recibos, comprobantes de liquidacion) desarrollado por WadePTCZ. No es un modelo entrenado de forma independiente, sino un paquete de despliegue que agrupa tres pesos oficiales de PaddleOCR (PP-OCRv6_medium_det, PP-OCRv6_medium_rec y ch_RepSVTR_rec) junto con la logica de decodificacion CTC restringida por conjunto de caracteres y generacion de candidatos N-best.

Su funcion dentro de la tuberia es la de un decodificador especializado: en lugar de aceptar la salida CTC convencional del reconocedor, aplica una restriccion de alfabeto segun el tipo de campo (solo digitos, solo fechas, solo identificadores fiscales, solo importes) y conserva las k mejores hipotesis para que las etapas posteriores (E4, resolutor de restricciones, y E5/E6, con modelos de decision o VLM) elijan el valor final. El paquete pesa 157 MB en 20 archivos y se distribuye con licencia Apache-2.0 para los pesos de terceros.

La relevancia actual del proyecto radica en su enfoque "cero VLM" por defecto: demuestra que una tuberia clasica de OCR mas postprocesado simbolico puede competir con modelos vision-language en extraccion de campos estructurados, reservando los VLM para una segunda lectura opcional. El modelo esta etiquetado para chino y ingles, con enfasis en documentos de Taiwan.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Deteccion: LCNetV4 + RepLKFPN + cabeza DB. Reconocimiento: LCNetV4 + EncoderWithLightSVTR + cabeza CTC. Segundo reconocedor: SVTRv2 (ch_RepSVTR_rec) |
| Parametros totales | Aproximadamente 40.8 M en conjunto (15.5 M deteccion + 19 M reconocimiento + 6.3 M segundo reconocedor) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de vision, procesa regiones de imagen, no secuencias de texto) |
| Tipos de cuantizacion | No disponible en la informacion proporcionada |
| Idiomas soportados | Chino (zh) e ingles (en) |
| Licencia | Apache-2.0 (pesos de terceros); parametros propios del proyecto sin licencia seleccionada |
| Formato de pesos | Pesos PaddlePaddle (carpetas de modelo PaddleX, con SHA256SUMS.txt por carpeta) |

## Arquitectura y entrenamiento

El paquete no entrena ni ajusta ningun peso: reutiliza los modelos oficiales de PaddleOCR publicados por PaddlePaddle. El detector PP-OCRv6_medium_det combina una columna vertebral LCNetV4 con el cuello RepLKFPN y una cabeza de segmentacion DB para localizar cajas de texto. El reconocedor PP-OCRv6_medium_rec usa LCNetV4 con un encoder EncoderWithLightSVTR y una cabeza CTC; en inferencia solo se emplea la rama CTC. El segundo reconocedor, ch_RepSVTR_rec, es un modelo SVTRv2 (Du et al., ICCV 2025) que se usa como pista adicional (R2) para campos de tipo fecha, recortando la region con un 20 % de margen vertical extra antes de volver a leer.

La innovacion no reside en la arquitectura neuronal sino en el decodificado: un hook a nivel de clase captura la matriz de probabilidades CTC y la remapea a un alfabeto restringido por tipo de campo. Sobre ese alfabeto se generan las k mejores hipotesis, que se conservan junto con la lectura del segundo reconocedor para que el resolutor de restricciones de E4 seleccione el valor final. No se documentan en la informacion disponible el volumen de datos de entrenamiento, la composicion del dataset ni el uso de RLHF o DPO, ya que los pesos son los originales de PaddlePaddle.

## Capacidades

- Deteccion y reconocimiento de texto en imagenes y PDF de documentos fiscales taiwaneses (facturas, recibos, comprobantes).
- Decodificacion CTC restringida por conjunto de caracteres segun tipo de campo: digitos, fechas, identificadores fiscales (统编) e importes monetarios.
- Generacion de candidatos N-best por campo, con conservacion de multiples hipotesis para etapas posteriores.
- Segunda lectura de campos de fecha mediante ch_RepSVTR_rec con margen vertical ampliado.
- Extraccion de campos estructurados en formato JSON con claves por sistema (E1, E1b, E2, E3, E4, E5, E6), flags de validacion de restricciones y estructura de esquema (slots, items, checks, pairs).
- Procesamiento de documentos multipagina (imagen o PDF, una imagen por pagina).
- Soporte bilingue chino-ingles en el reconocimiento de texto.
- Integracion con la tuberia completa AxiomOCR mediante API web, Python o paquete de despliegue.

## Casos de uso

- Digitalizacion de facturas taiwanesas: la decodificacion restringida a digitos y fechas reduce errores en campos como numero de factura, fecha de emision e identificador fiscal, donde un OCR generico confunde caracteres similares (0/O, 1/l).
- Extraccion de importes monetarios: al limitar el alfabeto a digitos y separadores decimales, se evitan lecturas espurias en el campo de total o subtotal, y las hipotesis N-best permiten al resolutor de E4 validar coherencia aritmetica.
- Procesamiento por lotes de comprobantes en contabilidad: la tuberia puede ejecutarse sobre PDF multipagina y devolver un JSON por pagina con los campos normalizados, lo que facilita la carga en sistemas de gestion.
- Validacion de identificadores fiscales: la restriccion de alfabeto y el formato de 8 digitos del 统编 taiwanes permiten descartar lecturas imposibles antes de consultar el registro publico de E4.
- Preprocesado para pipelines de auditoria: los candidatos N-best y las flags de restriccion sirven como senal de confianza para enrutar documentos dudosos a revision humana.
- Lectura de fechas en documentos con sellos o ruido: el segundo reconocedor con margen ampliado y la seleccion por gramatica de fecha mejoran la robustez en campos donde el texto esta parcialmente cubierto.
- Integracion en aplicaciones web de gestion documental: la API local (por defecto en el puerto 8000) permite subir imagenes o PDF y obtener el JSON estructurado, lo que simplifica prototipos de captura de gastos.

## Benchmarks y rendimiento

Los unicos resultados publicados en la informacion disponible corresponden a la tuberia completa AxiomOCR sobre un conjunto de referencia sintetico de pedidos de Taiwan, no al componente E3 de forma aislada:

| Metrica | Valor |
|---|---|
| Precision global en conjunto sintetico PO | 94.34 % |
| Precision en documentos manuscritos | 92.4 % a 94.2 % |
| Precision en documentos con sellos | 78.3 % a 72.0 % |

No se han publicado resultados de benchmarks por componente (E3 aislado) ni comparaciones con MMLU, HumanEval o GSM8K, que no aplican a un modelo de OCR. Los datos de evaluacion, la metodologia de puntuacion y las limitaciones se detallan en el archivo findings.md del repositorio GitHub.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB para el conjunto de los tres modelos en precision FP32, dado el tamano total de 157 MB de pesos.
- GPU recomendadas: cualquier GPU con al menos 2 GB de memoria; tarjetas consumer como GTX 1650, RTX 3050 o superiores son suficientes. Para procesamiento por lotes de alta resolucion se recomienda RTX 4090, A100 o H100.
- Cabe en GPU consumer: si, en practicamente cualquier GPU consumer moderna, e incluso en CPU para volumenes moderados.
- Opciones de despliegue: PaddleOCR y PaddleX (libreria declarada), con la API web incluida en el repositorio (webapp/app.py) y el runner de Python. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles en la informacion proporcionada. El JSON de salida incluye un campo summary con tiempos de ejecucion por etapa.

## Comparativa con modelos similares

| Modelo | Parametros | Tipo | Idiomas | Licencia | Enfoque |
|---|---|---|---|---|---|
| AxiomOCR-E3 | Aproximadamente 40.8 M (conjunto) | OCR clasico + decodificacion restringida | zh, en | Apache-2.0 (pesos de terceros) | Tuberia simbolica sin VLM por defecto |
| PaddleOCR PP-OCRv6 (base) | 15.5 M + 19 M | OCR clasico | Multiidioma | Apache-2.0 | Reconocimiento generico sin restriccion de alfabeto |
| OCRia-1 | No disponible | VLM de OCR | No disponible | No disponible | Lectura mediante modelo vision-language, usado como segundo lector en E6 |
| H2O-Lightning-4B | 4 B | Modelo de decision | No disponible | No disponible | Seleccion de candidatos en E5 |

La comparacion directa con alternativas de la misma categoria es limitada porque E3 es un componente de una tuberia propietaria y no un modelo autonomo. Frente a PaddleOCR base, anade la restriccion de alfabeto y los candidatos N-best; frente a enfoques VLM como OCRia-1, reduce el coste computacional al evitar un modelo de miles de millones de parametros en la ruta por defecto.

## Limitaciones y advertencias

- El paquete no contiene pesos entrenados por el autor: son los originales de PaddlePaddle, por lo que hereda sus sesgos y limitaciones de reconocimiento.
- Los parametros propios del proyecto (JSON de compuertas, parametros del resolutor, ranker .pkl, modelo LiLT de nombres de comercio) no tienen licencia seleccionada y el autor se reserva los derechos; esto afecta a la reutilizacion comercial de la tuberia completa, no de los pesos de terceros.
- El archivo .pkl es un pickle de scikit-learn: solo debe cargarse desde fuentes de confianza por el riesgo de ejecucion de codigo arbitrario.
- El modelo esta orientado a documentos taiwaneses y solo declara soporte de chino e ingles; su rendimiento en otros idiomas o formatos de documento no esta validado.
- La precision en documentos con sellos es notablemente inferior (72.0 % a 78.3 %), lo que exige revision humana o el uso de las etapas E4/E5/E6 en esos casos.
- Los resultados de 94.34 % proceden de un conjunto sintetico de referencia, no de un corpus real a gran escala; el autor advierte que los conjuntos de desarrollo y prueba estan etiquetados como tales en findings.md.
- Riesgo de alucinacion: al ser un modelo discriminativo de OCR, no genera texto libre, pero la decodificacion restringida puede forzar una lectura valida segun el alfabeto aunque el texto real sea distinto; los candidatos N-best y las flags de restriccion deben usarse como senal de confianza.
- No se documentan tecnicas de cuantizacion ni formatos alternativos de pesos, lo que limita su despliegue fuera del ecosistema PaddleX.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/WadePTCZ/AxiomOCR-E3-charset-ctc-nbest
- Repositorio GitHub del proyecto: https://github.com/wadePTCZ/AxiomOCR
- Modelo E1 (OCR de pagina completa): https://huggingface.co/WadePTCZ/AxiomOCR-E1-fullpage-ocr
- Modelo E1b (reconocimiento por ROI): https://huggingface.co/WadePTCZ/AxiomOCR-E1b-roi-rec-once
- Modelo E2 (votacion multi-pista con TTA): https://huggingface.co/WadePTCZ/AxiomOCR-E2-tta-multitrack-vote
- Modelo E4 (resolutor de restricciones): https://huggingface.co/WadePTCZ/AxiomOCR-E4-constraint-solver
- Modelo E5 (modelo de decision H2O-Lightning-4B): https://huggingface.co/WadePTCZ/AxiomOCR-E5-decider-h2o-lightning-4b
- Modelo E6 (fusion con doble lector OCRia-1): https://huggingface.co/WadePTCZ/AxiomOCR-E6-dual-reader-ocria1
- Pesos base PP-OCRv6_medium_det: https://huggingface.co/PaddlePaddle/PP-OCRv6_medium_det
- Pesos base PP-OCRv6_medium_rec: https://huggingface.co/PaddlePaddle/PP-OCRv6_medium_rec
- Pesos base ch_RepSVTR_rec: https://huggingface.co/PaddlePaddle/ch_RepSVTR_rec
- Organizacion PaddlePaddle en Hugging Face: https://huggingface.co/PaddlePaddle
- Paper PP-OCRv6: arXiv 2606.13108 (referenciado en la model card)
- Paper SVTRv2: Du et al., ICCV 2025 (referenciado en la model card)
